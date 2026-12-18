# Movie Recommendation System

Pick a title and adjust the suggestion count. Try RRR to see Magadheera among related films. The app encodes genres, keywords, actors and director using TF-IDF and ranks other titles by cosine similarity. Scores measure feature overlap, not ratings.

Expand movies.csv by adding unique titles with all five fields. Separate cast members with | and use spaces between keywords. The included 18-film catalog is a small hand-curated example.

## Run in Windows Command Prompt

Install Python 3.11 and open Command Prompt in the extracted folder containing app.py.

```bat
py -3.11 -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python test_app.py
python -m streamlit run app.py
```

The test exits silently on success. Use Ctrl+C in the terminal to stop the process.
