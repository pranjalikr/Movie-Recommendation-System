from flask import Flask, request, jsonify, render_template
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import requests

app = Flask(__name__)

# ─────────────────────────────────────────────────────────────────────────────
#  TMDB CONFIG  →  Get your FREE key at https://www.themoviedb.org/settings/api
#  Replace the string below with your key, then save and restart app.py
# ─────────────────────────────────────────────────────────────────────────────
TMDB_API_KEY = "YOUR_TMDB_API_KEY_HERE"
TMDB_BASE    = "https://api.themoviedb.org/3"
TMDB_IMG_W500  = "https://image.tmdb.org/t/p/w500"
TMDB_IMG_W1280 = "https://image.tmdb.org/t/p/w1280"
TMDB_IMG_W185  = "https://image.tmdb.org/t/p/w185"
TMDB_IMG_W92   = "https://image.tmdb.org/t/p/w92"

# ─── Load & prepare dataset ───────────────────────────────────────────────────
print("Loading dataset...")
df = pd.read_csv('movie_dataset.csv')

for f in ['genres', 'keywords', 'tagline', 'cast', 'director']:
    df[f] = df[f].fillna('')

df['combined'] = (df['genres'] + ' ' + df['keywords'] + ' ' +
                  df['cast']   + ' ' + df['director'] + ' ' + df['tagline'])

print("Building TF-IDF similarity matrix...")
tfidf      = TfidfVectorizer(stop_words='english')
tfidf_mat  = tfidf.fit_transform(df['combined'])
similarity = cosine_similarity(tfidf_mat)
indices    = pd.Series(df.index, index=df['title'].str.lower()).drop_duplicates()
print(f"Ready! {len(df)} movies indexed.")


# ─── TMDB helpers ─────────────────────────────────────────────────────────────
def tmdb_search(title, year=None):
    params = {"api_key": TMDB_API_KEY, "query": title, "language": "en-US"}
    if year:
        params["year"] = year
    try:
        r = requests.get(f"{TMDB_BASE}/search/movie", params=params, timeout=5)
        results = r.json().get("results", [])
        if results:
            m = results[0]
            poster = f"{TMDB_IMG_W500}{m['poster_path']}" if m.get('poster_path') else None
            return m['id'], poster
    except Exception:
        pass
    return None, None


def tmdb_details(tmdb_id):
    if not tmdb_id:
        return {}
    try:
        params = {"api_key": TMDB_API_KEY,
                  "append_to_response": "credits,watch/providers,videos"}
        r    = requests.get(f"{TMDB_BASE}/movie/{tmdb_id}", params=params, timeout=6)
        data = r.json()

        poster   = f"{TMDB_IMG_W500}{data['poster_path']}"   if data.get('poster_path')   else None
        backdrop = f"{TMDB_IMG_W1280}{data['backdrop_path']}" if data.get('backdrop_path') else None

        cast = []
        for c in data.get('credits', {}).get('cast', [])[:8]:
            cast.append({
                "name":      c['name'],
                "character": c.get('character', ''),
                "photo":     f"{TMDB_IMG_W185}{c['profile_path']}" if c.get('profile_path') else None
            })

        crew     = data.get('credits', {}).get('crew', [])
        director = next((c['name'] for c in crew if c.get('job') == 'Director'), '')

        # Watch providers — prefer India, fall back to US
        wp_all    = data.get('watch/providers', {}).get('results', {})
        wp        = wp_all.get('IN') or wp_all.get('US') or {}
        streaming = []
        for p in wp.get('flatrate', [])[:6]:
            streaming.append({
                "name": p['provider_name'],
                "logo": f"{TMDB_IMG_W92}{p['logo_path']}" if p.get('logo_path') else None
            })

        trailer = None
        for v in data.get('videos', {}).get('results', []):
            if v.get('type') == 'Trailer' and v.get('site') == 'YouTube':
                trailer = f"https://www.youtube.com/watch?v={v['key']}"
                break

        return {
            "tmdb_id":           tmdb_id,
            "poster":            poster,
            "backdrop":          backdrop,
            "title":             data.get('title', ''),
            "overview":          data.get('overview', ''),
            "tagline":           data.get('tagline', ''),
            "runtime":           data.get('runtime'),
            "vote_average":      round(data.get('vote_average', 0), 1),
            "vote_count":        data.get('vote_count', 0),
            "release_date":      data.get('release_date', ''),
            "genres":            [g['name'] for g in data.get('genres', [])],
            "director":          director,
            "cast":              cast,
            "streaming":         streaming,
            "trailer":           trailer,
            "homepage":          data.get('homepage', ''),
            "budget":            data.get('budget', 0),
            "revenue":           data.get('revenue', 0),
            "original_language": data.get('original_language', ''),
            "status":            data.get('status', ''),
        }
    except Exception as e:
        print(f"TMDB detail error: {e}")
        return {}


# ─── Recommendation engine ────────────────────────────────────────────────────
def recommend(movie_title, top_n=8):
    title_lower = movie_title.strip().lower()
    if title_lower not in indices:
        matches = [t for t in indices.index if title_lower in t]
        if not matches:
            return None, []
        title_lower = matches[0]

    idx    = indices[title_lower]
    scores = sorted(enumerate(similarity[idx]), key=lambda x: x[1], reverse=True)
    top    = scores[1:top_n + 1]

    results = []
    for i, score in top:
        row  = df.iloc[i]
        year = str(row.get('release_date', ''))[:4]
        tmdb_id, poster = tmdb_search(row['title'], year if year.isdigit() else None)
        results.append({
            'title':        row['title'],
            'genres':       row['genres'],
            'vote_average': round(float(row.get('vote_average', 0)), 1),
            'release_date': year,
            'similarity':   round(float(score) * 100, 1),
            'overview':     str(row.get('overview', '')),
            'tmdb_id':      tmdb_id,
            'poster':       poster,
        })

    return df.iloc[idx]['title'], results


# ─── Flask routes ─────────────────────────────────────────────────────────────
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/recommend')
def api_recommend():
    movie = request.args.get('movie', '').strip()
    if not movie:
        return jsonify({'error': 'Please provide a movie name'}), 400
    matched, results = recommend(movie)
    if matched is None:
        return jsonify({'error': f'Movie "{movie}" not found.'}), 404
    return jsonify({'query': movie, 'matched': matched, 'recommendations': results})

@app.route('/api/movie/<int:tmdb_id>')
def api_movie_detail(tmdb_id):
    data = tmdb_details(tmdb_id)
    if not data:
        return jsonify({'error': 'Details not found'}), 404
    return jsonify(data)

@app.route('/api/search')
def api_search():
    q = request.args.get('q', '').strip().lower()
    if not q or len(q) < 2:
        return jsonify([])
    matches = df[df['title'].str.lower().str.contains(q, na=False)]['title'].head(8).tolist()
    return jsonify(matches)

if __name__ == '__main__':
    app.run(debug=True, port=5000)