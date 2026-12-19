"""Curated, introductory lessons. Not a substitute for local agronomy advice."""
import re

LESSONS = [
    {"id":"soil", "title":"Know your soil", "emoji":"🌱", "level":"Beginner", "category":"Soil & nutrients", "summary":"Healthy soil gives roots air, suitable water and nutrients.", "steps":["Observe whether the soil feels sandy, crumbly or sticky when moist.", "Check whether water drains instead of pooling for long periods.", "Use a local soil test to guide pH and nutrient decisions."], "tip":"Avoid working very wet soil, which can damage structure."},
    {"id":"compost", "title":"Make and use compost", "emoji":"🍂", "level":"Beginner", "category":"Soil & nutrients", "summary":"Finished compost can improve soil structure and organic matter.", "steps":["Mix dry brown materials with fresh green plant material.", "Keep the pile damp, not soaked, and give it air by turning when needed.", "Use compost once it is dark, crumbly and smells earthy."], "tip":"Avoid adding meat or pet waste to a simple home compost pile."},
    {"id":"planting", "title":"Sow seeds and transplant", "emoji":"🌻", "level":"Beginner", "category":"Planting", "summary":"Good timing, depth and spacing help seedlings establish.", "steps":["Select crops suited to your season and growing area.", "Follow the seed packet for depth and spacing.", "Water gently after sowing, and protect young plants from extremes."], "tip":"Label each row with the crop and date planted."},
    {"id":"watering", "title":"Water wisely", "emoji":"💧", "level":"Beginner", "category":"Water & weather", "summary":"Water the root zone based on soil moisture and crop needs.", "steps":["Check moisture a few centimetres below the surface before watering.", "Water near the roots rather than routinely soaking leaves.", "Use mulch and consider drip irrigation to reduce wasted water."], "tip":"Avoid fixed watering schedules without checking weather and soil."},
    {"id":"sunlight", "title":"Understand sunlight and climate", "emoji":"☀️", "level":"Beginner", "category":"Water & weather", "summary":"Light, temperature and season determine what grows well.", "steps":["Watch how many hours of direct sun your site receives.", "Choose varieties recommended for the local growing season.", "Prepare shade, wind shelter or frost protection if needed."], "tip":"Leafy greens and fruiting vegetables can have different light needs."},
    {"id":"pests", "title":"Spot pest and disease problems", "emoji":"🐞", "level":"Beginner", "category":"Plant health", "summary":"Regular observation helps detect problems early.", "steps":["Inspect both sides of leaves and look for changes over time.", "Identify the likely cause before choosing a treatment.", "Start with prevention, hygiene and appropriate non-chemical controls."], "tip":"Follow local guidance and product labels before applying crop protection products."},
    {"id":"weeds", "title":"Manage weeds", "emoji":"🌿", "level":"Beginner", "category":"Plant health", "summary":"Weeds compete with crops for light, water and nutrients.", "steps":["Remove young weeds before they set seed.", "Mulch around crops without burying their stems.", "Keep tools and bed edges tidy."], "tip":"Protect nearby crop roots when hoeing."},
    {"id":"harvest", "title":"Harvest and handle produce", "emoji":"🥕", "level":"Beginner", "category":"Harvest", "summary":"Harvest at suitable maturity and keep produce clean.", "steps":["Learn the maturity signs for each crop you grow.", "Use clean hands, containers and cutting tools.", "Keep harvests shaded and follow crop-specific storage guidance."], "tip":"Record yields to learn what works in your garden."},
]

STOPWORDS = {"how", "do", "i", "the", "a", "an", "is", "can", "to", "for", "of", "my", "what", "should", "often", "with", "and", "in", "on", "about"}
ALIASES = {"seedlings":"planting", "seeds":"planting", "sowing":"planting", "irrigation":"watering", "water":"watering", "fertilizer":"soil", "fertiliser":"soil", "nutrients":"soil", "bugs":"pests", "insects":"pests", "vegetables":"planting", "crop":"planting", "crops":"planting"}

def search_lessons(query: str):
    words = [w for w in re.findall(r"[a-z]+", query.lower()) if len(w) > 1 and w not in STOPWORDS]
    if not words:
        return []
    ranked = []
    for lesson in LESSONS:
        title = lesson["title"].lower()
        body = " ".join([lesson["category"], lesson["summary"], *lesson["steps"], lesson["tip"]]).lower()
        score = sum(4 * (word in title) + 1 * (word in body) + 6 * (ALIASES.get(word) == lesson["id"]) + 5 * (word == lesson["id"]) for word in words)
        if score:
            ranked.append((score, lesson))
    return [lesson for _, lesson in sorted(ranked, key=lambda pair: -pair[0])]
