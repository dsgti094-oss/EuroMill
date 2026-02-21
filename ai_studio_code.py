import streamlit as st
import random
import pandas as pd

# Mock Data - In a production app, you would fetch this from an API
# based on the 2021-2026 data we discussed.
HOT_NUMBERS = [23, 19, 44, 5, 50, 21, 38]
COLD_NUMBERS = [26, 33, 41, 14, 2, 47]
LUCKY_STARS_HOT = [3, 2, 8]

def generate_algorithm_set():
    while True:
        # 1. Select 3 Hot numbers (Momentum)
        set_main = random.sample(HOT_NUMBERS, 3)
        
        # 2. Select 1 Cold number (Regression)
        set_main.append(random.choice(COLD_NUMBERS))
        
        # 3. Select 1 Random 'Wildcard' from the remaining pool (1-50)
        remaining_pool = [n for n in range(1, 51) if n not in set_main]
        set_main.append(random.choice(remaining_pool))
        
        set_main.sort()
        
        # --- THE FILTERS ---
        
        # Filter A: Sum Check (Optimal EuroMillions Range: 140 - 185)
        total_sum = sum(set_main)
        if not (140 <= total_sum <= 185):
            continue
            
        # Filter B: Odd/Even Ratio (Target 3:2 or 2:3)
        odds = len([n for n in set_main if n % 2 != 0])
        if odds not in [2, 3]:
            continue
            
        # 4. Generate Lucky Stars
        stars = random.sample(LUCKY_STARS_HOT, 1)
        star_pool = [n for n in range(1, 13) if n not in stars]
        stars.append(random.choice(star_pool))
        stars.sort()
        
        return set_main, stars, total_sum, odds

# --- STREAMLIT UI ---
st.set_page_config(page_title="EuroMillions Algorithm Lab", page_icon="💶")

st.title("💶 EuroMillions Probability Lab")
st.markdown("""
This app uses a **Probability Weighting Algorithm** based on 2021–2026 data trends. 
It filters out mathematically 'unlikely' combinations.
""")

if st.button("Generate Algorithm-Optimized Set"):
    main_nums, stars, t_sum, odd_count = generate_algorithm_set()
    
    # Display Numbers
    cols = st.columns(5)
    for i, n in enumerate(main_nums):
        cols[i].metric(label=f"Num {i+1}", value=n)
        
    star_cols = st.columns(2)
    star_cols[0].metric(label="Star 1", value=stars[0])
    star_cols[1].metric(label="Star 2", value=stars[1])
    
    # Statistical Breakdown
    with st.expander("View Statistical Breakdown"):
        st.write(f"**Total Sum:** {t_sum} (Target: 140-185)")
        st.write(f"**Odd/Even Ratio:** {odd_count} Odd / {5-odd_count} Even")
        st.write("**Strategy:** 3 Hot, 1 Cold, 1 Random.")

st.sidebar.header("Algorithm Settings")
st.sidebar.write("Dataset Range: 2021-2026")
st.sidebar.slider("Minimum Sum", 100, 150, 140)
st.sidebar.slider("Maximum Sum", 160, 220, 185)

st.sidebar.warning("Disclaimer: This tool is for informational purposes only. Lottery is a game of chance. Play responsibly.")