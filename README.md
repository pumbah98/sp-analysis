# 🎵 Spotify Track Analysis — What Makes a Song Popular?

## Overview
Analysis of 3,000+ Spotify tracks across multiple playlists to understand
what audio features drive popularity and how songs cluster into listening archetypes.

## Key Questions
- Which audio features correlate most with popularity?
- Can we identify distinct "types" of songs using unsupervised learning?
- How well can we predict a track's popularity from its audio features alone?

## Key Findings
- **Energy** and **danceability** show the strongest positive correlation with popularity
- **Acousticness** and **instrumentalness** correlate negatively with popularity
- K-Means clustering (k=5) identifies clear archetypes: Dance/Pop, Rock, Acoustic, Urban, Ambient
- A Gradient Boosting model predicts popularity with MAE ≈ 12 points (R² ≈ 0.38)
  — decent, but confirms that audio features alone don't explain everything (label, promotion, timing matter)

## Tech Stack
- Python · pandas · scikit-learn · matplotlib · seaborn
- Spotify Web API

## Structure
