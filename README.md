# The-Movie-Recommendation-System
This system will recommend movies similar to the movie selected.
# Content-Based Recommendation System

A simple content-based recommendation app built with Streamlit. It uses TF-IDF vectorization and cosine similarity to suggest items similar to the one you select.

Live App: (Add your Render URL here)

=====Overview=====

The user selects an item from a dropdown and clicks a button. The app finds the most similar items based on their text content and displays the top recommendations.

=====How It Works=====

1.The text column is cleaned (lowercase, punctuation and special characters removed, stopwords removed, missing values replaced with an empty string).
2.The cleaned text is converted into vectors using TfidfVectorizer.
3.Cosine similarity is computed between all items.
4.The recommend(item_name, top_n=5) function returns the top N most similar items.
5.Streamlit displays the results in a simple interface.

=====Features=====

-Dropdown to select an item.
-Button to generate recommendations.
-Clear display of the top recommended items.

=====Technologies Used=====

-Programming Language: Python
-Libraries: Pandas, NLTK, scikit-learn, Streamlit
-Dataset: (Add dataset name and source here)
-Deployment: Render
-Version Control: Git & GitHub

=====Project Structure=====

├── app.py
├── requirements.txt
├── README.md
├── movies.joblib
├── similarities.joblib

Install the required libraries:

pip install -r requirements.txt

=====Author=====

Omkar Jadhav