# 🎬 Movie Recommendation System

A content-based Movie Recommendation System built using the TMDB 5000 Movies Dataset. This project recommends movies similar to a selected movie based on metadata such as genres, keywords, cast, and overview.

---
![Movie Recommender UI](images/app_screenshot.png)

## Features

*  Content-based movie recommendation
*  Uses NLP techniques (TF-IDF / CountVectorizer)
*  Cosine similarity for accurate recommendations
*  Combines multiple features (genres, cast, keywords, overview)
*  Interactive UI (Streamlit / Web App)

---

##  Tech Stack

* **Programming Language:** Python
* **Libraries:** Pandas, NumPy, Scikit-learn, NLTK
* **Visualization:** Matplotlib / Seaborn
* **Deployment:** Streamlit / Flask (if applicable)
* **Tools:** Git, GitHub

---

##  Project Structure

```
movies_recommendation_system/
│
├── app.py / apps.py        # Main application file
├── similarity.pkl          # Precomputed similarity matrix (not uploaded due to size)
├── movie_dict.pkl          # Processed movie data (not uploaded)
├── requirements.txt        # Dependencies
├── Procfile                # Deployment config
├── setup.sh                # Setup script
├── README.md               # Project documentation
└── data/                   # Dataset (if included)
```

---

## ⚙️ How It Works

1. Data preprocessing and feature engineering are performed on the TMDB dataset
2. Text data is converted into numerical vectors using NLP techniques
3. Cosine similarity is computed between movies
4. Based on similarity scores, top-N recommended movies are returned

---

##  Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Raju0344/movies_recommendation_system.git
cd movies_recommendation_system
```

---

### 2. Create virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Run the application

```bash
streamlit run apps.py
```

---

##  Note on Large Files

Due to GitHub file size limitations, `.pkl` files (such as `similarity.pkl` and `movie_dict.pkl`) are not included in this repository.

 You can:

* Generate them by running the preprocessing notebook/script
* Or modify the code to load data dynamically

---

##  Dataset

* TMDB 5000 Movies Dataset
* Contains movie metadata such as genres, cast, crew, keywords, and overview

---

##  Future Improvements

* Add collaborative filtering
* Build hybrid recommendation system
* Deploy on cloud (Streamlit Cloud / AWS)
* Add user authentication & personalization

---

## 👨 Author

* **Raju Kumar**
* GitHub: https://github.com/Raju0344

---

##  Contributing

Feel free to fork this repo and improve the project. Contributions are welcome!

---

##  License

This project is licensed under the MIT License.
