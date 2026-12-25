"""Smart Wardrobe recommender: score outfits against weather + occasion."""
import argparse, json

WARDROBE = [
    {"name": "Cotton T-shirt + jeans", "warmth": 2, "rain_ok": False, "occasions": ["casual", "college"]},
    {"name": "Hoodie + joggers", "warmth": 4, "rain_ok": True, "occasions": ["casual", "travel"]},
    {"name": "Formal shirt + trousers", "warmth": 3, "rain_ok": True, "occasions": ["office", "interview"]},
    {"name": "Rain jacket + shorts", "warmth": 2, "rain_ok": True, "occasions": ["casual", "travel"]},
    {"name": "Sweater + jacket", "warmth": 5, "rain_ok": True, "occasions": ["casual", "office", "travel"]},
]

def ideal_warmth(temp_c: float) -> int:
    if temp_c >= 30: return 1
    if temp_c >= 24: return 2
    if temp_c >= 18: return 3
    if temp_c >= 12: return 4
    return 5

def recommend(temp_c, condition, occasion):
    target = ideal_warmth(temp_c)
    scored = []
    for item in WARDROBE:
        score = 10 - abs(item["warmth"] - target) * 2
        if condition == "rain" and not item["rain_ok"]:
            score -= 5
        if occasion in item["occasions"]:
            score += 3
        scored.append({**item, "score": score})
    return sorted(scored, key=lambda x: -x["score"])

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--temp", type=float, default=28)
    p.add_argument("--condition", default="sunny", choices=["sunny", "rain", "cloudy", "cold"])
    p.add_argument("--occasion", default="casual")
    a = p.parse_args()
    print(json.dumps(recommend(a.temp, a.condition, a.occasion)[:3], indent=2))
