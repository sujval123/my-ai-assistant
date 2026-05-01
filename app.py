import streamlit as st
import numpy as np
import math

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="OmniPredict: Physics-Based AI", page_icon="🧬")

# --- THE MATH & PHYSICS ENGINE ---
def calculate_omni_probability(energy, resistance, focus):
    """
    Logic: Probability P is a function of Work (W) vs Friction (f).
    In Physics: W = F * d. 
    Here: z = (Energy * Focus) - (Resistance * Complexity)
    """
    # Mathematical constants
    EULER_NUMBER = math.e
    
    # Physics-inspired Logic: 
    # Net Force (z) = (Driving Force) - (Resistive Force)
    driving_force = energy * focus
    resistive_force = resistance * 1.5
    z = (driving_force - resistive_force) / 5  # Normalized
    
    # Sigmoid Function (Standard in Machine Learning & Statistics)
    # Maps any value to a 0% to 100% range
    probability = 1 / (1 + math.pow(EULER_NUMBER, -z))
    return probability

# --- USER INTERFACE ---
st.title("🧬 OmniPredict AI")
st.write("This assistant uses Physics-based force logic to predict the probability of any event.")

# User describes the event
event_desc = st.text_input("What event are we predicting?", placeholder="e.g. Getting 1k views on my new video")

col1, col2 = st.columns(2)

with col1:
    energy = st.slider("Energy/Effort Input (Joules-equivalent)", 1, 10, 5)
    focus = st.slider("Focus/Precision (Vector Direction)", 1, 10, 5)

with col2:
    resistance = st.slider("External Resistance (Friction)", 1, 10, 5)
    complexity = st.number_input("Task Complexity Factor", value=1.0)

if st.button("Analyze Probability"):
    if event_desc:
        result = calculate_omni_probability(energy, resistance, focus)
        percentage = result * 100
        
        st.subheader(f"Prediction for: {event_desc}")
        st.metric("Probability of Success", f"{percentage:.2f}%")
        
        # Physics & Math explanation for your PCMC profile
        with st.expander("View Logic & Formulas"):
            st.write("This prediction uses the **Logistic Distribution** formula:")
            st.latex(r"P(s) = \frac{1}{1 + e^{-(\Sigma Forces)}}")
            st.write("Where energy and focus act as forward vectors, and resistance acts as a counter-force.")
    else:
        st.error("Please enter an event description first!")

st.divider()
st.caption("Powered by Stochastic Physics Logic | Built for Sri Sujval")
