# Movie Recommender System

A Streamlit-based application that recommends movies similar to a user's selected movie using machine learning.

## Overview

This project implements a content-based movie recommendation system that analyzes movie features and suggests the top 5 most similar movies based on similarity metrics.

## Features

- **Movie Selection**: Browse and select from a dataset of movies
- **Smart Recommendations**: Get 5 personalized movie recommendations based on your selection
- **Fast & Efficient**: Uses pre-computed similarity matrices for instant results

## Project Structure

```
Movie Recommender/
├── app.py                      # Main Streamlit application
├── first.ipynb                 # Jupyter notebook for data exploration/preprocessing
├── movie_dict.pkl              # Serialized movie data dictionary
├── similarity.pkl              # Pre-computed similarity matrix
├── tmdb_5000_movies.csv        # Movie dataset
├── tmdb_5000_credits.csv       # Credits/cast dataset
└── movie/                      # Virtual environment
```

## Requirements

- Python 3.x
- Streamlit
- Pandas
- Pickle

## Installation

1. Activate the virtual environment:
   ```bash
   movie\Scripts\activate
   ```

2. Install required packages:
   ```bash
   pip install streamlit pandas
   ```

## Usage

Run the Streamlit app:

```bash
streamlit run app.py
```

Then:
1. Select a movie from the dropdown menu
2. Click the "Recommend" button
3. View your 5 personalized movie recommendations

## How It Works

The recommendation system uses cosine similarity to compare movies based on features like:
- Genre
- Keywords
- Cast
- Crew

The model recommends the 5 most similar movies (excluding the selected movie itself).

## Data Source

- **tmdb_5000_movies.csv**: Movie metadata from The Movie Database (TMDb)
- **tmdb_5000_credits.csv**: Credits and cast information
- **Dataset link**:"https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata"

## Notes

- Make sure `movie_dict.pkl` and `similarity.pkl` are in the same directory as `app.py`
- These pickle files should be pre-generated from the notebook data processing
