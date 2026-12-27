\# 🎬 Netflix Content Clustering and Finder



!\[Python](https://img.shields.io/badge/Python-3.12-blue)

!\[scikit-learn](https://img.shields.io/badge/scikit--learn-1.6.1-orange)

!\[Streamlit](https://img.shields.io/badge/App-Streamlit-red)



Describe what you want to watch and get matching Netflix titles.



\### 🚀 \[Try the live app](https://netflix-content-clustering-8xrqhfpu2q9cpkpb64hmky.streamlit.app/)



!\[App screenshot](app\_screenshot.png)



\## ⚙️ How it works



```mermaid

flowchart LR

&#x20;   A\[Text] --> B\[Cleaning] --> C\[TF-IDF] --> D\[SVD] --> E\[K-Means] --> F\[Closest titles]

```



\## 📊 Model comparison



| Model | Clusters | Silhouette | Davies-Bouldin |

|---|---|---|---|

| \*\*K-Means\*\* ✅ | 14 | \*\*0.098\*\* | \*\*3.16\*\* |

| Gaussian Mixture | 15 | 0.091 | 3.21 |

| Agglomerative | 6 | 0.065 | 3.25 |



Higher Silhouette and lower Davies-Bouldin are better.



\## 🔍 Key findings

\- Movies (5,377) outnumber TV Shows (2,410)

\- TV Shows rose from about 30% to 35% of additions between 2019 and 2020

\- Clusters include anime, stand-up comedy, documentaries and horror



\## ⚠️ Limitations

\- Clusters overlap

\- The app searches only within the predicted cluster

\- No viewing data to test recommendations



\## 🛠️ Tools

Python, Pandas, Scikit-learn, NLTK, Streamlit

