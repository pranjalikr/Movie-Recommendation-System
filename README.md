# 🎬 CineMatch — Movie Recommendation System
### College Mini Project | Data Science | Python + Flask

---

## What This Project Does
Content-based movie recommendation system using:
- **TF-IDF Vectorization** on genres, cast, keywords, director
- **Cosine Similarity** to find the most similar movies
- **Flask** backend API
- **Beautiful HTML/CSS/JS** frontend

---

## Project Structure
```
movie-recommender/
├── app.py                  ← Flask backend (ML logic + API)
├── movie_dataset.csv       ← Dataset (you download this)
├── requirements.txt        ← Python dependencies
├── templates/
│   └── index.html          ← Frontend UI
└── README.md
```

---

## Setup Instructions

### Step 1 — Download the dataset
Go to: https://github.com/rashida048/Some-NLP-Projects/blob/master/movie_dataset.csv
Click **Raw** → Right click → Save As → save as `movie_dataset.csv` in the project folder

### Step 2 — Install dependencies
Open terminal in VS Code (Ctrl + `) and run:
```bash
pip install flask pandas numpy scikit-learn matplotlib
```

### Step 3 — Run the app
```bash
python app.py
```

### Step 4 — Open in browser
Go to: http://localhost:5000

---

## How It Works (for your report/viva)

1. **Load Data**: Read movie_dataset.csv with pandas
2. **Feature Engineering**: Combine genres + keywords + cast + director into one text string
3. **TF-IDF**: Convert text into numerical vectors (measures word importance)
4. **Cosine Similarity**: Measure angle between vectors to find similar movies
5. **API**: Flask exposes `/api/recommend?movie=Avatar` endpoint
6. **Frontend**: JavaScript fetches results and renders cards dynamically

---

## API Endpoints
- `GET /` — Main UI
- `GET /api/recommend?movie=Avatar` — Get 8 recommendations
- `GET /api/search?q=inc` — Autocomplete search

---

## Technologies Used
| Layer | Technology |
|-------|-----------|
| Language | Python 3 |
| ML Library | scikit-learn |
| Data | pandas, numpy |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Algorithm | TF-IDF + Cosine Similarity |