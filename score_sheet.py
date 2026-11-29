import streamlit as st
import pandas as pd
from datetime import datetime
st.set_page_config(
    page_title="BEST Robotics Score Calculator",
    page_icon="🤖",
)#makes it a litttle bit more fun and adds a robot emoji to the tab

total_score = 0 #part of the actual code

st.title("🤖 BEST Robotics Score Calculator")

st.markdown("""
### Match Scoring System

Use this tool to quickly calculate scores during practice and competition matches.

*Created by Carlos Toledo*
""")

st.divider()
col1, col2 = st.columns(2)
with col1:
    driver = st.selectbox ("driver:",["Caleb", "Carlos", "Jimmy", "Hunter"])
with col2:
    game_type= st.selectbox("Game type:", ["practice", "qualifiers", "semifinals", "finals", "website test"])
#HEATING PLATES   
heating_plates = st.number_input("how many plates were on the warmer?: ", min_value=0, step=1)
if heating_plates > 0:
    heating_plates_salad = st.number_input("how many were salad?: ", min_value=0, step=1)
    total_score = heating_plates_salad * 15  # Assuming each salad plate is worth 15 points!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    heating_plates_pizza = st.number_input("how many were pizza?: ", min_value=0, step=1)
    total_score += heating_plates_pizza * 35  # Assuming each pizza plate is worth 10 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    heating_plates_sandwich = st.number_input("how many were sandwiches?: ", min_value=0, step=1)
    total_score += heating_plates_sandwich * 55  # Assuming each sandwich plate is worth 15 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    heating_plates_water = st.number_input("any water on the plates?: ", min_value=0, step=1)
    total_score += heating_plates_water * 12  # Assuming each water plate is worth 12 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    if not (heating_plates_salad + heating_plates_pizza + heating_plates_sandwich) == heating_plates:
        st.write("the total amount of plates on the warmer does not match the total amount of plates entered for each type. Please check your inputs.")
#ON ROBOT OR IN FIELD
on_robot_field = st.number_input("how many plates were on the robot or in the field?: ", min_value=0, step=1)
if on_robot_field > 0:
    on_robot_field_salad = st.number_input("how many were salad?: ", min_value=0, step=1, key="on_robot_field_salad")
    total_score += on_robot_field_salad * 10  #  each salad plate is worth 10 points!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    on_robot_field_pizza = st.number_input("how many were pizza?: ", min_value=0, step=1, key="on_robot_field_pizza")
    total_score += on_robot_field_pizza * 30  #  each pizza plate is worth 30 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    on_robot_field_sandwich = st.number_input("how many were sandwiches?: ", min_value=0, step=1, key="on_robot_field_sandwich")
    total_score += on_robot_field_sandwich * 50  #  each sandwich plate is worth 50 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    on_robot_field_water = st.number_input("any water on the plates?: ", min_value=0, step=1, key="on_robot_field_water")
    total_score += on_robot_field_water * 12  # each water plate is worth 12 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    if not (on_robot_field_salad + on_robot_field_pizza + on_robot_field_sandwich) == on_robot_field:
        st.write("the total amount of plates on the robot or in the field does not match the total amount of plates entered for each type. Please check your inputs.")
#BALANCE BUFFET
in_balance_buffet = st.number_input("how many plates were on the balance buffet?: ", min_value=0, step=1)
if in_balance_buffet > 0:
    in_balance_buffet_salad = st.number_input("how many were salad?: ", min_value=0, step=1, key="in_balance_buffet_salad")
    total_score += in_balance_buffet_salad * 30  #  each salad plate is worth 30 points!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    in_balance_buffet_pizza = st.number_input("how many were pizza?: ", min_value=0, step=1, key="in_balance_buffet_pizza")
    total_score += in_balance_buffet_pizza * 45  # Assuming each pizza plate is worth 35 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    in_balance_buffet_sandwich = st.number_input("how many were sandwiches?: ", min_value=0, step=1, key="in_balance_buffet_sandwich")
    total_score += in_balance_buffet_sandwich * 65  # Assuming each sandwich plate is worth 65 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    in_balance_buffet_water = st.number_input("any water on the plates?: ", min_value=0, step=1, key="in_balance_buffet_water")
    total_score += in_balance_buffet_water *12   # Assuming each water plate is worth 12 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
#DINING TABLES
in_dine_tables = st.number_input("any plates on the dine tables?: ", min_value=0, step=1, key="in_dine_table")
if in_dine_tables > 0:
    in_dine_tables_salad = st.number_input("how many were salad?: ", min_value=0, step=1, key="in_dine_tables_salad")
    total_score += in_dine_tables_salad * 50  #  each salad plate is worth 50 points!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    in_dine_tables_pizza = st.number_input("how many were pizza?: ", min_value=0, step=1, key="in_dine_tables_pizza")
    total_score += in_dine_tables_pizza * 80  # Assuming each pizza plate is worth 80 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    in_dine_tables_sandwich = st.number_input("how many were sandwiches?: ", min_value=0, step=1, key="in_dine_tables_sandwich")
    total_score += in_dine_tables_sandwich * 100  # Assuming each sandwich plate is worth 100 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    in_dine_tables_water = st.number_input("any water on the plates?: ", min_value=0, step=1, key="in_dine_tables_water")
    total_score += in_dine_tables_water * 12  # Assuming each water plate is worth 12 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
#QUALITY CHECK
in_quality_check = st.number_input("how many plates were in the quality check?: ", min_value=0, step=1)
if in_quality_check > 0:
    in_quality_check_salad = st.number_input("how many were salad?: ", min_value=0, step=1, key="in_quality_check_salad")
    total_score += in_quality_check_salad * 5  # Assuming each salad plate is worth 5 points!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    
    in_quality_check_pizza = st.number_input("how many were pizza?: ", min_value=0, step=1, key="in_quality_check_pizza")
    total_score += in_quality_check_pizza * 15  # Assuming each pizza plate is worth 15 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    in_quality_check_sandwich = st.number_input("how many were sandwiches?: ", min_value=0, step=1, key="in_quality_check_sandwich")
    total_score += in_quality_check_sandwich * 25  # Assuming each sandwich plate is worth 25 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    in_quality_check_water = st.number_input("any water on the plates?: ", min_value=0, step=1, key="in_quality_check_water")
    total_score += in_quality_check_water * 2  # Assuming each water plate is worth 2 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
    if not (in_quality_check_salad + in_quality_check_pizza + in_quality_check_sandwich) == in_quality_check:
            st.write("the total amount of plates in the quality check does not match the total amount of plates entered for each type. Please check your inputs.")
#RANDOM INDEPENDENT WATER
independent_water = st.number_input("how many waters were independent (not on a plate)?: ", min_value=0, step=1)
if independent_water > 0:
   qca_independent_water = st.number_input("how many were ALONE the quality check?: ", min_value=0, step=1, key="independent_water")
   total_score += qca_independent_water * 2  #  each independent water is worth 2 points 
   on_robot_field_independent_water = st.number_input("how many were ALONE on the robot or in the field?: ", min_value=0, step=1, key="on_robot_field_independent_water")
   total_score += on_robot_field_independent_water * 4  # Assuming each independent water is worth 4 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
#INGREDIENTS DROPPED
if ingredients_dropped := st.checkbox("did we drop any ingredients?:", value=False):
    lettuce_dropped = st.checkbox("did we drop the lettuce? (yes/no) (y/n): ", value=False)
    if lettuce_dropped == True:
        total_score += 4  #   dropped lettuce  adds 4 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
    tomato_dropped = st.checkbox("did we drop the tomatoes?:", value=False)
    if tomato_dropped == True:
        total_score += 4  #   tomato adds 4 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
    grain_dropped = st.checkbox("did we drop all the bread including on top?:", value=False)
    if grain_dropped == True:
        total_score += 8  #  grain adds 8 points 
    fridge_ingredients = st.checkbox("did we drop all fridge ingredients?:", value=False)
    if fridge_ingredients == True:
        total_score += 8  #  fridge ingredients adds 8 points 
    drone_pulled = st.checkbox("did we pull the drone to the tape?:", value=False)
    if drone_pulled == True:
        total_score += 8  # Assuming drone pull adds 8 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
    water_dropped = st.checkbox("did we drop the water?:", value=False)
    if water_dropped == True:
        total_score += 4  #  water adds 4 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

st.metric(
    label="🏆 Total Score",#prettier than previous text
    value=total_score
)

import requests
from datetime import datetime


WEB_APP_URL = "https://script.google.com/macros/s/AKfycbx-b-vKv-6MKPKWYSR1guJr4Jng2TJYeXyHUVi8BJ-ADTnGWShwlU0E9qxdhJFmNCneDg/exec"
# 1. Read existing rows from Google Sheets
response = requests.get(WEB_APP_URL).json()
if len(response) > 1:
    df = pd.DataFrame(response[1:], columns=response[0])
    df["Total Points"] = pd.to_numeric(df["Total_Points"])
else:
    df = pd.DataFrame(columns=["Time", "Driver", "Game_Type", "Total_Points"])

# 2. Save button
if st.button("💾 Save Match Score to Google Sheets", type="primary", use_container_width=True):
    payload = {
        "Time": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "Driver": driver,
        "Game_Type": game_type,
        "Total_Points": total_score,  
        "on_warmer": heating_plates,
        "on_field": on_robot_field,
        "on_balance": in_balance_buffet,
        "in_quality_check": in_quality_check,
        "in_dine_tables": in_dine_tables,
    }
    requests.post(WEB_APP_URL, json=payload)
    st.success(f"Saved {game_type} score for {driver} to Google Sheets!")
    st.rerun()

# 3. Practice vs. Match Progress Graph
if not df.empty:
    st.divider()
    st.subheader("📈 Driver Progress: Practice vs. Match")
    df["Series"] = df["Driver"] + " (" + df["Game_Type"] + ")"
    df["Run"] = df.groupby("Series").cumcount() + 1
    chart_data = df.pivot(index="Run", columns="Series", values="Total_Points")
    st.line_chart(chart_data)
st.divider()
st.subheader(f"📊 Average Scores for {game_type} ignoring lowest score")
# 1. Filter the data for just the selected game_type
filtered_df = df[df["Game_Type"] == game_type]

# 2. Sort scores highest-to-lowest and drop the single lowest score ([:-1])
scores_without_lowest = filtered_df["Total_Points"].sort_values(ascending=False)[:-1]

# 3. Calculate the average and display the metric
avg_score = scores_without_lowest.mean()
st.metric(label="Average Score", value=f"{avg_score:.2f}")

st.divider()
st.write("Quick link to the Google Sheet: [https://docs.google.com/spreadsheets/d/1pakLMU-jnfT6w1yUPBD6ftvaB8_4AY6Kb_uWsMoj1HA/edit?usp=sharing")