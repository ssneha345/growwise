"""GrowWise: beginner-friendly farming guide with Redis-backed search caching."""
import os
from pathlib import Path
import streamlit as st
from farming import LESSONS, search_lessons
from cache import cached_search, cache_health

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="GrowWise | Learn farming", page_icon="🌱", layout="wide", initial_sidebar_state="expanded")
st.markdown("""<style>
.stApp {background: #f8fbf6; color: #1b3527;}
.block-container {padding-top: 1.7rem; max-width: 1180px;}
.hero-title {font-size: clamp(2.1rem, 4vw, 3.5rem); line-height:1.1; font-weight:800; color:#174c32; margin:.4rem 0;}
.subtitle {font-size:1.1rem; color:#496759; max-width:750px;}
.topic-chip {display:inline-block; padding:.3rem .75rem; border-radius:99px; background:#e8f4e7; color:#285b36; font-weight:600; font-size:.82rem; margin-right:.35rem;}
.small-muted {color:#557064; font-size:.9rem;}
[data-testid="stSidebar"] {background:#eff6eb;}
</style>""", unsafe_allow_html=True)

with st.sidebar:
    st.header("🌿 GrowWise")
    st.caption("Practical farming basics, one step at a time")
    page = st.radio("Explore", ["🏡 Home", "📚 Learning library", "🔎 Search", "✅ Starter checklist"], label_visibility="collapsed", key="page")
    st.divider()
    st.subheader("Your learning path")
    st.progress(0.25, text="Start with soil, sunlight and water")
    st.caption("Tip: farming practices depend on your climate, crop and soil. Check local extension guidance.")
    ok, status = cache_health()
    if ok:
        st.success("Redis search cache connected", icon="✅")
    else:
        st.info("Search works without Redis. " + status, icon="ℹ️")


def lesson_card(lesson, expanded=False):
    with st.expander(f"{lesson['emoji']}  {lesson['title']}  ·  {lesson['level']}", expanded=expanded):
        st.write(lesson['summary'])
        st.markdown("**What to do**")
        for index, step in enumerate(lesson['steps'], 1):
            st.write(f"{index}. {step}")
        st.markdown("**Remember:** " + lesson['tip'])


if page == "🏡 Home":
    a, b = st.columns([1.15, 1], vertical_alignment="center")
    with a:
        st.markdown('<span class="topic-chip">BEGINNER FRIENDLY</span><span class="topic-chip">PRACTICAL LESSONS</span>', unsafe_allow_html=True)
        st.markdown('<div class="hero-title">Grow your farming knowledge 🌱</div>', unsafe_allow_html=True)
        st.markdown('<p class="subtitle">Learn soil care, sowing, watering, crop health and harvesting with simple lessons you can use in a garden or small farm.</p>', unsafe_allow_html=True)
        st.button("Explore lessons →", type="primary", use_container_width=True, on_click=lambda: st.session_state.update(page="📚 Learning library"))
    with b:
        st.image(str(ROOT / "assets" / "farm.png"), use_container_width=True)
    st.subheader("Start with these essentials")
    left, center, right = st.columns(3)
    for col, key, pic in zip([left, center, right], ["soil", "planting", "watering"], ["seedling.png", "farm.png", "irrigation.png"]):
        lesson = next(l for l in LESSONS if l["id"] == key)
        with col:
            st.image(str(ROOT / "assets" / pic), use_container_width=True)
            st.markdown(f"**{lesson['emoji']} {lesson['title']}**")
            st.caption(lesson["summary"])
    st.info("This is an educational guide, not crop-specific pesticide, fertilizer or irrigation advice.")

elif page == "📚 Learning library":
    st.title("📚 Learning library")
    st.write("Choose a subject and work through short, actionable lessons.")
    category = st.selectbox("Topic", ["All topics"] + sorted({l['category'] for l in LESSONS}))
    subset = [l for l in LESSONS if category == "All topics" or l["category"] == category]
    st.caption(f"{len(subset)} lessons")
    for i, lesson in enumerate(subset):
        lesson_card(lesson, expanded=i == 0)

elif page == "🔎 Search":
    st.title("🔎 Search farming basics")
    st.write("Ask about compost, seed sowing, watering, pests, harvesting and more.")
    with st.form("search_form"):
        query = st.text_input("What would you like to learn?", placeholder="e.g. How often should I water seedlings?", max_chars=160)
        submitted = st.form_submit_button("Search lessons", type="primary")
    if submitted:
        if not query.strip():
            st.warning("Enter a topic or question to search.")
        else:
            matches, source = cached_search(query)
            st.caption(f"{len(matches)} matching lessons · {source}")
            if matches:
                for i, item in enumerate(matches):
                    lesson_card(item, expanded=i == 0)
            else:
                st.info("No exact lesson found. Try words like soil, water, compost, pests, seeds or harvest.")
    st.caption("Search covers the built-in lesson library, not the live internet.")

else:
    st.title("✅ First-garden checklist")
    st.write("Use these steps to prepare a small planting area.")
    items = [
        "Choose a place with suitable sunlight for your crop.",
        "Check drainage and observe your soil texture.",
        "Add mature compost when appropriate.",
        "Choose locally suitable seeds and check their packet instructions.",
        "Plan access to clean watering and drainage.",
        "Sow or transplant at the recommended depth and spacing.",
        "Check moisture and inspect plants regularly.",
        "Record planting dates, observations and harvests.",
    ]
    for i, item in enumerate(items):
        st.checkbox(item, key=f"step_{i}")
    complete = sum(st.session_state.get(f"step_{i}", False) for i in range(len(items)))
    st.progress(complete / len(items), text=f"{complete} of {len(items)} complete")
    if complete == len(items):
        st.balloons()
        st.success("Ready to grow! Keep learning and adjust to your local conditions.")

st.divider()
st.caption("GrowWise · Beginner farming education | Visuals generated with Microsoft Copilot.")
