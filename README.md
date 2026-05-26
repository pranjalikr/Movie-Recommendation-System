# 🎬 CineMatch — Movie Recommendation System

A content-based movie recommendation system built with Python and Flask that suggests similar movies using TF-IDF Vectorization and Cosine Similarity. Developed as a Data Science mini project.

## 📌 About

CineMatch analyzes movie metadata such as genres, cast, keywords, and director to find and recommend the most similar movies. It features a Flask-powered backend API and a dynamic HTML/CSS/JS frontend that renders recommendations as interactive cards.

## ✨ Features

✅ **Content-Based Recommendations** 🎥 – Suggests movies based on genres, cast, keywords, and director.  
✅ **TF-IDF Vectorization** 🔢 – Converts movie metadata into meaningful numerical vectors.  
✅ **Cosine Similarity** 📐 – Measures similarity between movies to find the best matches.  
✅ **REST API** ⚡ – Flask backend exposes clean endpoints for recommendations and search.  
✅ **Autocomplete Search** 🔍 – Real-time movie search suggestions as you type.  
✅ **Dynamic UI** 🎨 – JavaScript-powered frontend renders recommendation cards instantly.  

## 🚀 How It Works

1️⃣ **Load Data** – Movie dataset is read using Pandas.  
2️⃣ **Feature Engineering** – Genres, keywords, cast, and director are combined into a single text string.  
3️⃣ **TF-IDF** – Text is converted into numerical vectors measuring word importance.  
4️⃣ **Cosine Similarity** – Angle between vectors is calculated to find the most similar movies.  
5️⃣ **API** – Flask exposes `/api/recommend?movie=Avatar` for recommendations.  
6️⃣ **Frontend** – JavaScript fetches results and renders movie cards dynamically.  

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Language | Python 3 🐍 |
| ML Library | Scikit-learn 🤖 |
| Data Processing | Pandas, NumPy 📊 |
| Backend | Flask ⚙️ |
| Frontend | HTML, CSS, JavaScript 🎨 |
| Algorithm | TF-IDF + Cosine Similarity 🔢 |

## 📂 Project Structure

```
movie-recommender/
├── app.py              # Flask backend (ML logic + API)
├── movie_dataset.csv   # Dataset
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # Frontend UI
└── README.md
```

## 🌐 API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /` | Main UI |
| `GET /api/recommend?movie=Avatar` | Get 8 movie recommendations |
| `GET /api/search?q=inc` | Autocomplete search |

## ⚙️ Installation & Setup

**1. Download the dataset:**

Go to: https://github.com/rashida048/Some-NLP-Projects/blob/master/movie_dataset.csv

Click **Raw** → Right click → **Save As** → save as `movie_dataset.csv` in the project folder.

**2. Install dependencies:**
```bash
pip install flask pandas numpy scikit-learn matplotlib
```

**3. Run the app:**
```bash
python app.py
```

**4. Open in browser:**

Go to: http://localhost:5000

## 📈 Key Learnings

- Content-based filtering and recommendation logic
- TF-IDF vectorization and NLP-based feature engineering
- Cosine similarity for measuring text-based similarity
- REST API development with Flask
- Frontend and backend integration using JavaScript fetch
- Real-world dataset handling with Pandas

## 🔮 Future Improvements

- 🤝 Add collaborative filtering for hybrid recommendations
- 🌐 Deploy on cloud platform (Render / Heroku)
- 🎭 Add genre-based filtering and mood-based suggestions
- ⭐ Integrate movie ratings and reviews
- 📱 Build a mobile-friendly responsive UI
- 🔐 Add user accounts and saved watchlist

## 👩‍💻 Author

**Pranjali K**  
Artificial Intelligence & Data Science Student  
Passionate about Data Science, Machine Learning, and building impactful real-world applications.

- GitHub: [github.com/pranjalikr](https://github.com/pranjalikr)

## ⭐ Support

If you found this project helpful, give it a star ⭐ and feel free to contribute or share feedback!
