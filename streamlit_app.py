#!/usr/bin/env python3
"""Streamlit web app for age-specific nutrition guidance for sporty kids."""

import logging
import streamlit as st
from pathlib import Path
import sys

from guidance import Guidance
from service import pick_group

logger = logging.getLogger("sporty.streamlit")

# Fix path for nutrition.json on both local and Streamlit Cloud
app_dir = Path(__file__).parent.resolve()
sys.path.insert(0, str(app_dir))
nutrition_path = app_dir / "nutrition.json"

# Custom load_guidance with explicit path
import json

@st.cache_data
def load_guidance():
    """Load guidance from nutrition.json with explicit path resolution."""
    path = nutrition_path
    logger.info("Loading guidance from: %s", path)
    
    if not path.exists():
        error_msg = f"nutrition.json not found at {path}"
        logger.error(error_msg)
        st.error(f"❌ {error_msg}")
        st.stop()
    
    try:
        raw_items = json.loads(path.read_text(encoding="utf-8"))
        items = [Guidance(**item) for item in raw_items]
        logger.info("Loaded %s guidance group(s)", len(items))
        return items
    except Exception as e:
        error_msg = f"Failed to load guidance: {e}"
        logger.error(error_msg)
        st.error(f"❌ {error_msg}")
        st.stop()

# Page configuration
st.set_page_config(
    page_title="Sporty Kids Nutrition Guide",
    page_icon="⚽",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Custom CSS
st.markdown(
    """
    <style>
    .big-title { font-size: 2.5rem; font-weight: bold; color: #1f77b4; }
    .age-group { font-size: 1.3rem; font-weight: bold; color: #2ca02c; }
    .section-header { font-size: 1.2rem; font-weight: bold; color: #ff7f0e; margin-top: 1.5rem; }
    .red-flag { color: #d62728; font-weight: bold; }
    </style>
    """,
    unsafe_allow_html=True,
)

# Header
st.markdown('<div class="big-title">⚽ Sporty Kids Nutrition Guide</div>', unsafe_allow_html=True)
st.write("Personalized nutrition guidance based on age group and activity level.")

# Sidebar info
with st.sidebar:
    st.header("About")
    st.write(
        "This guide provides evidence-based nutrition recommendations for sporty kids aged 5–19. "
        "Always consult a pediatrician or sports nutritionist for personalized advice."
    )
    st.markdown("---")
    st.write("**Age Groups:**")
    st.write("• **5–9 years**: Under 10")
    st.write("• **10–12 years**: Pre-teens")
    st.write("• **13–19 years**: Teenagers")

# Load guidance data once
@st.cache_data
def load_data():
    return load_guidance()

all_guidance = load_data()

# Age input section
st.markdown("---")
col1, col2 = st.columns([2, 1])

with col1:
    age = st.number_input(
        "Enter child's age (years):",
        min_value=0,
        max_value=120,
        value=10,
        step=1,
    )

with col2:
    search_clicked = st.button("Get Guidance", type="primary")

# Process and display guidance
if search_clicked or age:
    try:
        guidance = pick_group(age, all_guidance)
        
        if guidance:
            # Display age group and range
            st.markdown(f'<div class="age-group">{guidance.label} ({guidance.age_range})</div>', unsafe_allow_html=True)
            st.write("")
            
            # Focus areas
            st.markdown('<div class="section-header">🎯 Focus Areas</div>', unsafe_allow_html=True)
            for item in guidance.focus:
                st.write(f"• {item}")
            
            # Key nutrients
            st.markdown('<div class="section-header">🥗 Key Nutrients</div>', unsafe_allow_html=True)
            for item in guidance.key_nutrients:
                st.write(f"• {item}")
            
            # Daily habits
            st.markdown('<div class="section-header">📅 Daily Habits</div>', unsafe_allow_html=True)
            for item in guidance.daily_habits:
                st.write(f"• {item}")
            
            # Snack ideas
            st.markdown('<div class="section-header">🍎 Snack Ideas</div>', unsafe_allow_html=True)
            for item in guidance.snack_ideas:
                st.write(f"• {item}")
            
            # Red flags
            st.markdown('<div class="section-header">⚠️ Red Flags (Consult a Professional)</div>', unsafe_allow_html=True)
            for item in guidance.red_flags:
                st.markdown(f'<div class="red-flag">• {item}</div>', unsafe_allow_html=True)
        else:
            st.warning(
                f"⚠️ Age **{age}** is outside our guidance range (5–19 years).\n\n"
                "For children under 5, please consult a pediatrician.\n\n"
                "For adults 20+, consider a sports nutritionist."
            )
    except Exception as e:
        st.error(f"Error retrieving guidance: {e}")
        logger.error("Error in streamlit app: %s", e)

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; font-size: 0.85rem; color: #888;'>"
    "This guide is for educational purposes only. Always consult qualified healthcare professionals.</p>",
    unsafe_allow_html=True,
)
