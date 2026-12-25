# Smart Wardrobe 👕

AI outfit recommendation based on weather, occasion and your wardrobe.

## Features
- Weather-aware suggestions via Weather API (temperature, rain, humidity)
- ML scoring (scikit-learn style feature scoring in Python) ranks outfits by comfort
- Node.js/Express REST API serving recommendations
- Clean JSON API, easy to plug into a frontend

## Tech Stack
Python · scikit-learn concepts · JavaScript · Node.js · Express · REST APIs · Weather API

## Run
```bash
# Python recommender demo
python3 src/recommender.py --temp 28 --condition sunny --occasion casual

# API server
cd src && npm install && node server.js   # http://localhost:3000/recommend?temp=18&condition=rain
```

## How it works
1. Weather API returns current conditions for the user's city.
2. Each wardrobe item is scored on warmth, rain-suitability and occasion fit.
3. Top-scoring combination is returned with a short explanation.

## Author
Harshwardhan Patil — 2026 B.Tech CSE (AI & Analytics), MIT-ADT Pune.

## Detailed design
- **Scoring model:** each outfit has a warmth rating (1–5), rain suitability and occasion tags. Ideal warmth is derived from temperature bands (≥30°C→1, ≥24→2, ≥18→3, ≥12→4, else 5). Score = `10 − 2×|warmth − ideal|`, −5 if raining and outfit is not rain-ok, +3 on occasion match. Top 3 ranked outfits are returned as JSON.
- **Two implementations, same logic:** Python CLI (`src/recommender.py`, argparse, no external calls needed for demo) and Node.js/Express REST API (`src/server.js`) so the logic can be consumed by a web/mobile frontend.
- **Weather integration:** designed around a Weather API response (temperature, condition); the demo accepts those as parameters so it runs offline without an API key. In production, fetch live conditions for the user's city and pass them to `/recommend`.

## API example
```
GET http://localhost:3000/recommend?temp=18&condition=rain&occasion=office
→ { "temp": 18, "condition": "rain", "occasion": "office",
    "recommendations": [ { "name": "Formal shirt + trousers", "score": 13, ... }, ... ] }
```

## Project structure
```
src/recommender.py   Python scoring engine + CLI
src/server.js        Express REST API (same scoring logic)
src/package.json     Node dependencies
requirements.txt     Python dependencies (scikit-learn, requests)
```

## Limitations & future work
- Wardrobe is a small built-in catalogue; next step is per-user wardrobe CRUD with a database.
- Scoring is a transparent rule-based model (interpretable, no training data needed); it can be replaced by a learned model (scikit-learn) trained on user accept/reject feedback.
- No live Weather API key is bundled; add your own key for real-time conditions.

## License
MIT — for learning/portfolio use.
