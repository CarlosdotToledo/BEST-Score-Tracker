import streamlit as st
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

    if not (in_balance_buffet_salad + in_balance_buffet_pizza + in_balance_buffet_sandwich) == in_balance_buffet:
        st.write("the total amount of plates on the balance buffet does not match the total amount of plates entered for each type. Please check your inputs.")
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

independent_water = st.number_input("how many waters were independent (not on a plate)?: ", min_value=0, step=1)
if independent_water > 0:
   qca_independent_water = st.number_input("how many were ALONE the quality check?: ", min_value=0, step=1, key="independent_water")
   total_score += qca_independent_water * 2  # Assuming each independent water is worth 2 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
   on_robot_field_independent_water = st.number_input("how many were ALONE on the robot or in the field?: ", min_value=0, step=1, key="on_robot_field_independent_water")
   total_score += on_robot_field_independent_water * 4  # Assuming each independent water is worth 4 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

if ingredients_dropped := st.checkbox("did we drop any ingredients?:", value=False):
    lettuce_dropped = st.checkbox("did we drop the lettuce? (yes/no) (y/n): ", value=False)
    if lettuce_dropped == True:
        total_score += 5  # Assuming each dropped lettuce plate adds 5 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
    tomato_dropped = st.checkbox("did we drop the tomatoes?:", value=False)
    if tomato_dropped == True:
        total_score += 5  # Assuming  tomato adds 5 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
    grain_dropped = st.checkbox("did we drop all the bread including on top?:", value=False)
    if grain_dropped == True:
        total_score += 5  # Assuming grain adds 5 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
    fridge_ingredients = st.checkbox("did we drop all fridge ingredients?:", value=False)
    if fridge_ingredients == True:
        total_score += 5  # Assuming fridge ingredients adds 5 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
    drone_pulled = st.checkbox("did we pull the drone to the tape?:", value=False)
    if drone_pulled == True:
        total_score += 5  # Assuming drone pull adds 5 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
    water_dropped = st.checkbox("did we drop the water?:", value=False)
    if water_dropped == True:
        total_score += 5  # Assuming water adds 5 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

st.metric(
    label="🏆 Total Score",#prettier than previous text
    value=total_score
)