# Netflix Content Clustering & Finder

Welcome to my **Netflix Content Clustering** project! It analyses 7,787 Netflix titles, groups similar ones using **text clustering**, and lets you find titles by describing what you want to watch.

**[🎬 Try the Live App](https://netflix-content-clustering-8xrqhfpu2q9cpkpb64hmky.streamlit.app/)**

---

## 🚀 Project Highlights

- Live **Streamlit app** that finds titles from a typed description
- Text processing with **TF-IDF and TruncatedSVD**
- Compared **three clustering models**
- **14 content clusters**, including anime, stand-up comedy and horror

---

## 📊 App Preview

![App screenshot](app_screenshot.png)

---

## 📝 Project Description

This project includes:

- Cleaning and preprocessing the Netflix dataset
- Exploring the data with **15 charts** and **3 hypothesis tests**
- Processing **description, genre and cast** text
- Clustering similar titles and naming each group

---

## ⚙️ How It Works

```mermaid
flowchart LR
    A[Text] --> B[Cleaning] --> C[TF-IDF] --> D[SVD] --> E[K-Means] --> F[Clusters]
```

---

## 🏆 Model Comparison

| Model | Clusters | Silhouette (higher is better) | Davies-Bouldin (lower is better) |
|---|:---:|:---:|:---:|
| **K-Means** ✅ | **14** | **0.098** | **3.16** |
| Gaussian Mixture | 15 | 0.091 | 3.21 |
| Agglomerative | 6 | 0.065 | 3.25 |

---

## 🛠️ Tools & Technologies

- **Python (pandas, matplotlib, seaborn)** – data cleaning and EDA
- **NLTK** – text preprocessing
- **scikit-learn** – TF-IDF, dimensionality reduction and clustering
- **Streamlit** – web app
- **Google Colab** – analysis notebook

---

## 📁 Folder Structure

```
netflix-content-clustering/
├── app.py
├── app_screenshot.png
├── netflix.csv
├── netflix_clusters.csv
├── netflix_kmeans_model.joblib
├── Netflix_Clustering_ML.ipynb
├── requirements.txt
└── README.md
```

---

## 🧭 How to Use

1. Open the [live app](https://netflix-content-clustering-8xrqhfpu2q9cpkpb64hmky.streamlit.app/)
2. Describe what you want to watch, such as `funny Christmas movie for family`
3. Click **Find titles**

### 🔎 Search Tips

Describe the **genre, mood or story**. Searching by exact title is not supported.

| If you want | Try typing |
|---|---|
| 😂 Comedy | `stand up comedy special` |
| 👻 Horror | `scary story in a haunted house` |
| ❤️ Romance | `romantic love story` |
| 👨‍👩‍👧 Family | `funny Christmas movie for family` |
| 🐉 Anime | `anime series with magic and battles` |
| 🌿 Documentary | `documentary about nature` |
| 💥 Action | `action movie with a cop` |
| 🚀 Sci-Fi | `science fiction space adventure` |

---

## 💡 Key Insights

| | Insight |
|:---:|---|
| 🎞️ | **Movies dominate** – 5,377 movies vs. 2,410 TV shows |
| 🌍 | **The United States leads** – 3,297 titles, followed by India with 990 |
| 🔞 | **Mature content is common** – TV-MA is the most frequent rating |
| 📺 | **TV share grew** – from about 30% of additions in 2019 to 35% in 2020 |
| ⏱️ | **Typical movie length** – about 99 minutes on average |

---

## ⚠️ Limitations

- Clusters overlap, as the low Silhouette score shows
- The app searches only within the predicted cluster
- No viewing data is available to test the recommendations

---

## 🔗 Repository Link

[GitHub Repository](https://github.com/Mah-creat/netflix-content-clustering)
