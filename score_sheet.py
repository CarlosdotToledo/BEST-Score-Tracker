import streamlit as st
import pandas as pd
from datetime import datetime
import requests
st.set_page_config(
    page_title="BEST Robotics Byte to Bite Score Calculator",
    page_icon="🤖",
)#makes it a litttle bit more fun and adds a little robot icon to the tab

total_score = 0 #part of the actual code

st.title("🤖 BEST Robotics Byte to Bite Score Calculator")

st.markdown("""
### Match Scoring System

Use this tool to quickly calculate scores during practice and competition matches.

*Created by Carlos Toledo, LECHS BEST #2414*
""")

st.divider()

WEB_APP_URL = "https://script.google.com/macros/s/AKfycbx-b-vKv-6MKPKWYSR1guJr4Jng2TJYeXyHUVi8BJ-ADTnGWShwlU0E9qxdhJFmNCneDg/exec"

@st.cache_data(ttl=60)
def fetch_sheet_data(WEB_APP_URL):
    response = requests.get(WEB_APP_URL).json()
    return response
response = fetch_sheet_data(WEB_APP_URL)
scores_holder = response["scores"]
df = pd.DataFrame(scores_holder[1:], columns=scores_holder[0]) if len(scores_holder) > 1 else pd.DataFrame()

teams_holder = response["teams"]
teams_df = pd.DataFrame(teams_holder[1:], columns=teams_holder[0]) if len(teams_holder) > 1 else pd.DataFrame(columns=["Team_ID", "password"])
# 2. Ask for Team Number


col1, col2, col3 = st.columns(3)
with col1:
    driver = st.text_input("Driver name:", placeholder="enter driver name here")
    driver = driver.strip()  # Remove leading/trailing whitespace
    driver = driver.upper()  # Convert to uppercase for consistency
    driver = driver if driver else "Unknown Driver"  # Default to "Unknown Driver" if empty
with col2:
    game_type= st.selectbox("Game type:", ["practice", "qualifiers", "semifinals","wildcard", "finals", "website test"])
with col3:
    Quadrant = st.selectbox("what color quadrant?:", ["Idk😕", "red🔴 ", "blue🔵", "green🟢", "yellow🟡"])
#HEATING PLATES   
heating_plates = st.number_input("HOW MANY PLATES WERE ON THE WARMER?: ", min_value=0, step=1)
if heating_plates > 0:
    heating_plates_salad = st.number_input("how many were salad? 🥗: ", min_value=0, step=1)
    total_score = heating_plates_salad * 15  # Assuming each salad plate is worth 15 points!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    heating_plates_pizza = st.number_input("how many were pizza? 🍕: ", min_value=0, step=1)
    total_score += heating_plates_pizza * 35  # Assuming each pizza plate is worth 10 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    heating_plates_sandwich = st.number_input("how many were sandwiches? 🥪: ", min_value=0, step=1)
    total_score += heating_plates_sandwich * 55  # Assuming each sandwich plate is worth 15 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    heating_plates_water = st.number_input("any water on the plates? 💧: ", min_value=0, step=1)
    total_score += heating_plates_water * 12  # Assuming each water plate is worth 12 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    if not (heating_plates_salad + heating_plates_pizza + heating_plates_sandwich) == heating_plates:
        st.write("the total amount of plates on the warmer does not match the total amount of plates entered for each type. Please check your inputs.")
#ON ROBOT OR IN FIELD
on_robot_field = st.number_input("HOW MANY PLATES WERE ON THE ROBOT OR IN THE FIELD?: ", min_value=0, step=1)
if on_robot_field > 0:
    on_robot_field_salad = st.number_input("how many were salad? 🥗: ", min_value=0, step=1, key="on_robot_field_salad")
    total_score += on_robot_field_salad * 10  #  each salad plate is worth 10 points!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    on_robot_field_pizza = st.number_input("how many were pizza? 🍕: ", min_value=0, step=1, key="on_robot_field_pizza")
    total_score += on_robot_field_pizza * 30  #  each pizza plate is worth 30 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    on_robot_field_sandwich = st.number_input("how many were sandwiches? 🥪: ", min_value=0, step=1, key="on_robot_field_sandwich")
    total_score += on_robot_field_sandwich * 50  #  each sandwich plate is worth 50 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    on_robot_field_water = st.number_input("any water on the plates? 💧: ", min_value=0, step=1, key="on_robot_field_water")
    total_score += on_robot_field_water * 12  # each water plate is worth 12 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    if not (on_robot_field_salad + on_robot_field_pizza + on_robot_field_sandwich) == on_robot_field:
        st.write("the total amount of plates on the robot or in the field does not match the total amount of plates entered for each type. Please check your inputs.")
#BALANCE BUFFET
in_balance_buffet = st.number_input("HOW MANY PLATES WERE ON THE BALANCE BUFFET?: ", min_value=0, step=1)
if in_balance_buffet > 0:
    in_balance_buffet_salad = st.number_input("how many were salad? 🥗: ", min_value=0, step=1, key="in_balance_buffet_salad")
    total_score += in_balance_buffet_salad * 25  #  each salad plate is worth 30 points!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    in_balance_buffet_pizza = st.number_input("how many were pizza? 🍕: ", min_value=0, step=1, key="in_balance_buffet_pizza")
    total_score += in_balance_buffet_pizza * 45  # Assuming each pizza plate is worth 35 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    in_balance_buffet_sandwich = st.number_input("how many were sandwiches? 🥪: ", min_value=0, step=1, key="in_balance_buffet_sandwich")
    total_score += in_balance_buffet_sandwich * 65  # Assuming each sandwich plate is worth 65 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    in_balance_buffet_water = st.number_input("any water on the plates? 💧: ", min_value=0, step=1, key="in_balance_buffet_water")
    total_score += in_balance_buffet_water *12   # Assuming each water plate is worth 12 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
#DINING TABLES
in_dine_tables = st.number_input("HOW MANY PLATES WERE ON THE DINING TABLES?: ", min_value=0, step=1, key="in_dine_table")
if in_dine_tables > 0:
    in_dine_tables_salad = st.number_input("how many were salad? 🥗: ", min_value=0, step=1, key="in_dine_tables_salad")
    total_score += in_dine_tables_salad * 60  #  each salad plate is worth 50 points!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    in_dine_tables_pizza = st.number_input("how many were pizza? 🍕: ", min_value=0, step=1, key="in_dine_tables_pizza")
    total_score += in_dine_tables_pizza * 80  # Assuming each pizza plate is worth 80 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    in_dine_tables_sandwich = st.number_input("how many were sandwiches? 🥪: ", min_value=0, step=1, key="in_dine_tables_sandwich")
    total_score += in_dine_tables_sandwich * 100  # Assuming each sandwich plate is worth 100 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    in_dine_tables_water = st.number_input("any water on the plates? 💧: ", min_value=0, step=1, key="in_dine_tables_water")
    total_score += in_dine_tables_water * 12  # Assuming each water plate is worth 12 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
    if not (in_dine_tables_salad + in_dine_tables_pizza + in_dine_tables_sandwich) == in_dine_tables:
        st.write("the total amount of plates on the dine tables does not match the total amount of plates entered for each type. Please check your inputs.")
#QUALITY CHECK
in_quality_check = st.number_input("HOW MANY PLATES WERE IN THE QUALITY CHECK?: ", min_value=0, step=1)
if in_quality_check > 0:
    in_quality_check_salad = st.number_input("how many were salad? 🥗: ", min_value=0, step=1, key="in_quality_check_salad")
    total_score += in_quality_check_salad * 5  # Assuming each salad plate is worth 5 points!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    
    in_quality_check_pizza = st.number_input("how many were pizza? 🍕: ", min_value=0, step=1, key="in_quality_check_pizza")
    total_score += in_quality_check_pizza * 15  # Assuming each pizza plate is worth 15 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    in_quality_check_sandwich = st.number_input("how many were sandwiches? 🥪: ", min_value=0, step=1, key="in_quality_check_sandwich")
    total_score += in_quality_check_sandwich * 25  # Assuming each sandwich plate is worth 25 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

    in_quality_check_water = st.number_input("any water on the plates? 💧: ", min_value=0, step=1, key="in_quality_check_water")
    total_score += in_quality_check_water * 6  # Assuming each water plate is worth 2 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
    if not (in_quality_check_salad + in_quality_check_pizza + in_quality_check_sandwich) == in_quality_check:
            st.write("the total amount of plates in the quality check does not match the total amount of plates entered for each type. Please check your inputs.")
#RANDOM INDEPENDENT WATER
independent_water = st.number_input("HOW MANY WATERS WERE INDEPENDENT (NOT ON A PLATE)?: ", min_value=0, step=1)
if independent_water > 0:
   qca_independent_water = st.number_input("how many were ALONE the quality check?: ", min_value=0, step=1, key="independent_water")
   total_score += qca_independent_water * 2  #  each independent water is worth 2 points 
   on_robot_field_independent_water = st.number_input("how many were ALONE on the robot or in the field?: ", min_value=0, step=1, key="on_robot_field_independent_water")
   total_score += on_robot_field_independent_water * 4  # Assuming each independent water is worth 4 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
   if not qca_independent_water + on_robot_field_independent_water == independent_water:
         st.write("the total amount of independent waters does not match the total amount of independent waters entered for each location. Please check your inputs.")
#INGREDIENTS DROPPED
if ingredients_dropped := st.checkbox("DID WE DROP ANY INGREDIENTS?:", value=False):
    lettuce_dropped = st.checkbox("did we drop the lettuce? 🥬: ", value=False)
    if lettuce_dropped == True:
        total_score += 4  #   dropped lettuce  adds 4 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
    tomato_dropped = st.checkbox("did we drop the tomatoes? 🍅: ", value=False)
    if tomato_dropped == True:
        total_score += 4  #   tomato adds 4 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
    grain_dropped = st.checkbox("did we drop all the bread including on top? 🍞: ", value=False)
    if grain_dropped == True:
        total_score += 8  #  grain adds 8 points 
    fridge_ingredients = st.checkbox("did we drop all fridge ingredients? 🧊: ", value=False)
    if fridge_ingredients == True:
        total_score += 8  #  fridge ingredients adds 8 points 
    drone_pulled = st.checkbox("did we pull the drone to the tape? 🚁: ", value=False)
    if drone_pulled == True:
        total_score += 8  # Assuming drone pull adds 8 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!
    water_dropped = st.checkbox("did we drop the water? 💧: ", value=False)
    if water_dropped == True:
        total_score += 4  #  water adds 4 points !!!!1!!!!!!!!!!!!!!!!!!!!!!!!!!

#NOTES AREA
st.metric(
    label="🏆 Total Score",#prettier than previous text
    value=total_score
)
notes = st.text_area("notes (optional):", placeholder="enter any notes here")

#TEAM IDENTIFICATION
Team = st.text_input("Enter your team number (or name/both):", placeholder="enter name and/or team number here")
matching_team = teams_df[teams_df["Team_ID"].astype(str) == Team]

# Login (if registered) OR Sign Up (if new)
if not matching_team.empty:
    saved_pw = str(matching_team.iloc[0]["password"])
    entered_pw = st.text_input("Enter your team password:", type="password")
    if entered_pw != saved_pw:
        if entered_pw:
            st.error("❌ Wrong password.")
        st.stop()
else:
    st.info(f"🆕 Team {Team} is not registered yet.  Create a password below to acces your graphs:")
    new_pw = st.text_input("Create team password:", type="password")
    if st.button("Register Team"):
        if new_pw:
            requests.post(WEB_APP_URL, json={"action": "register", "Team_ID": Team, "password": new_pw})
            st.success("✅ Registered! Logging you in...")
            st.rerun()
        else:
            st.warning("Please enter a password.")
    st.stop()

st.success(f"✅ Logged in as Team #{Team}")

# Save the score to Google Sheets
if st.button("💾 click here to save, and see your results", type="primary", use_container_width=True):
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
        "Team": Team,
        "Notes": notes,
        "Quadrant": Quadrant
    }
    requests.post(WEB_APP_URL, json=payload)
    st.success(f"Saved {game_type} score for {driver} to Google Sheets!")
    
       # Reset all inputs except your login state
    ##for key in list(st.session_state.keys()):
       # if key not in ["Team", "logged_in"]:  # <-- Keep whatever key(s) store your Team login
      #      del st.session_state[key]

    #returnn was here 


# 3.Practice vs. Match Progress Graph
if not df.empty:
    my_df = df[df["Team"].astype(str) == Team]
    team_df = df[df["Team"].astype(str) == Team]
    st.divider()
    st.subheader("📈Practice/Match History")
    my_df["Series"] = my_df["Driver"] + " (" + my_df["Game_Type"] + ")"
    my_df["Run"] = my_df.groupby("Series").cumcount() + 1
    chart_data = my_df.pivot(index="Run", columns="Series", values="Total_Points")
    st.line_chart(chart_data)
    st.divider()



if game_type == "finals":
        st.subheader(f"📊 Total Scores for {game_type}")
        # 1. Filter the data for just the selected game_type
        filtered_df = df[df["Game_Type"] == game_type]
        # 3. Calculate the average and display it
        Total_SCORES = filtered_df["Total_Points"].sum()
        st.metric(label="Total Score", value=f"{Total_SCORES:.2f}")
else: # Normal game types (practice, qualifiers, semifinals, wildcard, website test)
    st.subheader(f"📊 Average Scores for {game_type} excluding lowest score")
    # 1. Filter the data for just the selected game_type
    filtered_df = df[df["Game_Type"] == game_type]

    # 2. Sort scores highest-to-lowest and drop the single lowest score ([:-1])
    scores_without_lowest = filtered_df["Total_Points"].sort_values(ascending=False)[:-1]

    # 3. Calculate the average and display it
    avg_score = scores_without_lowest.mean()
    st.metric(label="Average Score excluding lowest score", value=f"{avg_score:.2f}")

st.subheader("📝 Recent Team Notes")

notes_df = team_df[team_df["Notes"].str.strip() != ""]
notes_df["Time"] = pd.to_datetime(notes_df["Time"], utc=True)

notes_df["Time"] = (
    notes_df["Time"]
    .dt.tz_convert("America/Chicago")
    .dt.strftime("%m/%d/%Y %I:%M %p")
)
if not notes_df.empty:
    st.dataframe(
        notes_df[["Time", "Driver", "Notes"]]
        .sort_values("Time", ascending=False),
        hide_index=True,
        use_container_width=True
    )
else:
    st.info("No notes have been added yet.")
st.divider()

st.subheader("🏆 Driver leaderboard")



if not team_df.empty:
    leaderboard = (
    team_df.groupby("Driver")["Total_Points"]
    .max()
    .sort_values(ascending=False)
    .reset_index()
    )

    leaderboard.columns = ["Driver", "Best Score"]

    leaderboard.insert(0, "Rank", range(1, len(leaderboard) + 1))

    leaderboard["Rank"] = leaderboard["Rank"].replace({
        1: "🥇",
        2: "🥈",
        3: "🥉"
    })

    st.dataframe(
        leaderboard,
        hide_index=True,
        use_container_width=True
    )
else:
    st.info("No scores have been saved yet.")
##if not PLAN TO PUT ALL OF THE NOTES WITH THE DATE THEY WROTE THEY NOTE ON HERE
st.divider()


if Team == "2414":
   HEADING = st.header("📊 Legacy Exclusive Area Below")
   st.divider()
   if not df.empty:
       st.subheader (f"Legacy VS other teams {game_type} scores")
       mode_df = df[df["Game_Type"] == game_type] 
       team_avgs = mode_df.groupby("Team")["Total_Points"].apply(
       lambda s: s.sort_values(ascending=False)[:-1].mean()
       if len(s) > 1
       else s.mean()
       )
       team_avgs = team_avgs.sort_values(ascending=False)
       st.metric ("Top Team🥇", str(team_avgs.index[0]), f"{team_avgs.iloc[0]:.1f} avg pts")
       st.bar_chart(team_avgs, x_label="Team", y_label="Average Score")
   else:
        st.write("There will be a legacy vs other teams graph here with other teams scores")
  
   st.subheader("🧭 Best Quadrant & Top Driver")
   
     # Get Team 2414 rows that have a Quadrant saved
   my_team = df[(df["Team"].astype(str) == "2414") & (df["Quadrant"].notna()) & (df["Quadrant"] != "")]


   if not my_team.empty:
        # 1. Find average points for each Quadrant (highest first)
        quad_avgs = my_team.groupby("Quadrant")["Total_Points"].mean().sort_values(ascending=False)
        best_quad = quad_avgs.index[0]
        best_quad_avg = quad_avgs.iloc[0]

        # 2. Find which Driver has the highest average in that Best Quadrant
        quad_rows = my_team[my_team["Quadrant"] == best_quad]
        driver_avgs = quad_rows.groupby("Driver")["Total_Points"].mean().sort_values(ascending=False)
        best_driver = driver_avgs.index[0]
        best_driver_avg = driver_avgs.iloc[0]

        # 3. Show the results simply
        col1, col2 = st.columns(2)
        col1.metric("Best Quadrant", best_quad, f"{best_quad_avg:.1f} avg pts")
        col2.metric(f"Best Driver in {best_quad}", best_driver, f"{best_driver_avg:.1f} avg pts")

        st.bar_chart(quad_avgs)
   else:
        st.info("dumb dummy did not enter any quadrant data yet for team 2414, so no quadrant analysis can be done.")


st.write("Built by Team 2414 (Legacy) for BEST teams — individual logs stay private to your team passcode, and aggregate tournament averages help benchmark the field.")