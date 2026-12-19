from farming import search_lessons

def test_water_search():
    assert any(item["id"] == "watering" for item in search_lessons("How to water seedlings?"))

def test_planting_alias():
    assert any(item["id"] == "planting" for item in search_lessons("seeds"))

def test_empty():
    assert search_lessons("   ") == []
