import streamlit as st
from random import randint

st.title("MRT-3 First and Last Trip Schedule Information System")
st.text("Mabuhay!")

st.markdown(
    """
    <style>
    /* MAIN BACKGROUND */
.stApp {
    background: linear-gradient(
        135deg,
        #EAF4FB,
        #FFFFFF,
        #FFF8E5
    );
    color: #191716;
}

/* FONT */
.stApp, h1, h2, h3, p, label,
span, li, input, button, th, td {
    font-family: "Courier New", monospace !important;
}

/* MAIN TITLE */
h1 {
    color: #123B5D;
    text-align: center;
}

/* SUBHEADINGS */
h2, h3 {
    color: #2878A8;
}

/* SELECT BOX */
div[data-baseweb="select"] > div {
    background-color: #EAF4FB;
    border: 1px solid #2878A8;
    border-radius: 10px;
}

/* TEXT INPUT */
div[data-baseweb="input"] > div {
    background-color: white;
    border: 1px solid #2878A8;
    border-radius: 10px;
}

/* BUTTONS */
.stButton > button {
    background-color: #123B5D;
    color: white;
    border-radius: 10px;
    border: none;
}

/* BUTTON HOVER */
.stButton > button:hover {
    background-color: #2878A8;
    color: white;
    border: 1px solid #F4C542;
}

/* TABLE */
[data-testid="stTable"] {
    background-color: white;
    border-radius: 10px;
}

/* SUCCESS MESSAGE */
[data-testid="stAlert"] {
    border-radius: 10px;
}
    </style>
    """, unsafe_allow_html=True)

# Travel Direction
travel_direction = st.selectbox(
    "Select travel direction:",
    ("Northbound", "Southbound"),
    index = None,
)

# Menu 
menu_option = ["View All Stations and Schedules", "Search Station", "Check Last Train Availability"]
if travel_direction != None:
    st.subheader("Main Menu")
    menu_option = st.selectbox(
        "Select an option:", 
        ("View All Stations and Schedules", "Search Station", "Check Last Train Availability"),
        index = None,
    )
    if menu_option != None:
        st.write("You selected:", menu_option)

if travel_direction == "Northbound":
 # NORTHBOUND
    station_info = [["CODE",  "NAME",   "LOCATION",   "FIRST TRIP",   "LAST TRIP"],
                ["YL13", "Taft Avenue", "Makati City", "last station",  "last station"],
                ["YL12", "Magallanes", "Makati City", "5:04 AM", "10:56 PM"],
                ["YL11", "Ayala", "Makati City", "5:02 AM", "10:56 PM"],
                ["YL10", "Buendia", "Makati City", "5:00 AM", "10:54 PM"],
                ["YL9", "Guadalupe", "Makati City", "4:56 AM", "10:50 PM"],
                ["YL8", "Boni", "Mandaluyong City", "4:54 AM", "10:48 PM"],
                ["YL7", "Shaw Boulevard", "Mandaluyong City", "4:52 AM", "10:46 PM"],
                ["YL6", "Ortigas", "Pasig City", "4:51 AM", "10:45 PM"],
                ["YL5", "Santalon-Annapolis", "Quezon City", "4:49 AM", "9:41 PM"],
                ["YL4", "Araneta Center-Cubao", "Quezon City", "4:46 AM", "9:38 PM"],
                ["YL3", "GMA - Kamuning", "Quezon City", "4:40 AM", "10:34 PM"],
                ["YL2", "Quezon Avenue", "Quezon City", "4:38 AM", "10:32 PM"],
                ["YL1", "North Avenue", "Quezon City", "4:36 AM", "10:30 PM"]]

    station_hours = [["5:04", "22:56"],
                ["5:02", "22:56"],
                ["5:00", "22:54"],
                ["4:56", "22:50"],
                ["4:54", "22:48"],
                ["4:52", "22:46"],
                ["4:51", "22:45"],
                ["4:49", "21:41"],
                ["4:46", "21:38"],
                ["4:40", "22:34"],
                ["4:38", "22:32"],
                ["4:36", "22:30"]]

    train_status = ["On Time", "Minor Delay", "Adjusted Last Trip"]

    shift = 2

# 1 - View All Stations and Schedules
    if menu_option == "View All Stations and Schedules":
         st.subheader("View All Stations and Schedules")
         st.table(station_info) 

# 2 - Search Station
    if menu_option == "Search Station":
        st.subheader("Search Station")
        search_station = st.text_input("Enter station code or name to search: ")
        if search_station != "":
            found = False
            for i in range(1, len(station_info)):
               if search_station.lower() == station_info[i][0].lower() or search_station.lower() == station_info[i][1].lower():
                   st.table([station_info[0], station_info[i]])
                   found = True
            if found == False:
                st.error("No station found. Please check the station code or name.")

# 3 - Check Last Train Availability
    if menu_option == "Check Last Train Availability":
         st.subheader("Check Last Train Availability")
         search_last_train = st.text_input("Enter station code or name: ")

         if search_last_train != "":
            found = False
            for i in range(1, len(station_info)):
               if search_last_train.lower() == station_info[i][0].lower() or search_last_train.lower() == station_info[i][1].lower():
                   found = True
                   station_index = i
                
            if found == False:
                  st.error("No station found. Please check the station code or name.")
            else:
                station_code = station_info[station_index][0]

                if "saved_station" not in st.session_state or st.session_state.saved_station != station_code:
                    st.session_state.saved_station = station_code
                    st.session_state.saved_status = randint(1, 3)
                status = st.session_state.saved_status

                st.write(f"Station Code: {station_code}")
                st.write(f"Station Name: {station_info[station_index][1]}")
                st.write(f"Last Trip: {station_info[station_index][4]}")
                st.write(f"Train Status: {train_status[status - 1]}")

                if station_code == "YL13":
                    st.warning("This is the last station. No trains depart from here.")
                else:
                    current_time = st.time_input("Enter current time (HH:MM): ")
                    current_minutes = current_time.hour * 60 + current_time.minute
                
                    first_trip = station_hours[station_index - shift][0]
                    last_trip = station_hours[station_index - shift][1]
                    first_minutes = int(first_trip[0:first_trip.index(":")]) * 60 + int(first_trip[first_trip.index(":")+1:])
                    last_minutes = int(last_trip[0:last_trip.index(":")]) * 60 + int(last_trip[last_trip.index(":")+1:])

                    if current_minutes < first_minutes:
                        st.warning(f"Service has not started yet. First trip is at {station_info[station_index][3]}.")
                    elif current_minutes <= last_minutes:
                        st.success("You can still catch the last trip.")
                        if status == 2:
                            st.info("Trains may be slightly delayed.")
                        elif status == 3:
                            st.info("The last trip may be adjusted. Please go to the station early.")
                    else:
                        st.error(f"Sorry, the last trip at {station_info[station_index][4]} has already left.")

                        

elif travel_direction == "Southbound":
# SOUTHBOUND

    station_info = [["CODE",  "NAME",   "LOCATION",   "FIRST TRIP",   "LAST TRIP"],
                     ["YL1", "North Avenue", "Quezon City", "4:36 AM", "10:30 PM"],
                     ["YL2", "Quezon Avenue", "Quezon City", "4:38 AM", "10:32 PM"],
                     ["YL3", "GMA - Kamuning", "Quezon City", "4:40 AM", "10:34 PM"],
                     ["YL4", "Araneta Center-Cubao", "Quezon City", "4:46 AM", "9:38 PM"],
                     ["YL5", "Santalon-Annapolis", "Quezon City", "4:49 AM", "9:41 PM"],
                     ["YL6", "Ortigas", "Pasig City", "4:51 AM", "10:45 PM"],
                     ["YL7", "Shaw Boulevard", "Mandaluyong City", "4:52 AM", "10:46 PM"],
                     ["YL8", "Boni", "Mandaluyong City", "4:54 AM", "10:48 PM"],
                     ["YL9", "Guadalupe", "Makati City", "4:56 AM", "10:50 PM"],
                     ["YL10", "Buendia", "Makati City", "5:00 AM", "10:54 PM"],
                     ["YL11", "Ayala", "Makati City", "5:02 AM", "10:56 PM"],
                     ["YL12", "Magallanes", "Makati City", "5:04 AM", "10:56 PM"],
                     ["YL13", "Taft Avenue", "Makati City", "last station",  "last station"]]

    station_hours =   [["4:36", "22:30"],
                     ["4:38", "22:32"],
                     ["4:40", "22:34"],
                     ["4:46", "21:38"],
                     ["4:49", "21:41"],
                     ["4:51", "22:45"],
                     ["4:52", "22:46"],
                     ["4:54", "22:48"],
                     ["4:56", "22:50"],
                     ["5:00", "22:54"],
                     ["5:02", "22:56"],
                     ["5:04", "22:56"]]
    train_status = ["On Time", "Minor Delay", "Adjusted Last Trip"]
    
    shift = 1
    
    # 1 - View All Stations and Schedules
    if menu_option == "View All Stations and Schedules":
             st.subheader("View All Stations and Schedules")
             st.table(station_info) 
    

    # 2 - Search Station
    if menu_option == "Search Station":
            st.subheader("Search Station")
            search_station = st.text_input("Enter station code or name to search: ")
            if search_station != "":
                found = False
                for i in range(1, len(station_info)):
                   if search_station.lower() == station_info[i][0].lower() or search_station.lower() == station_info[i][1].lower():
                       st.table([station_info[0], station_info[i]])
                       found = True
                if found == False:
                    st.error("No station found. Please check the station code or name.")
    
       
    # 3 - Check Last Train Availability
    if menu_option == "Check Last Train Availability":
        st.subheader("Check Last Train Availability")
        search_last_train = st.text_input("Enter station code or name: ")
    
        if search_last_train != "":
            found = False
            for i in range(1, len(station_info)):
                if search_last_train.lower() == station_info[i][0].lower() or search_last_train.lower() == station_info[i][1].lower():
                       found = True
                       station_index = i
                    
            if found == False:
                st.error("No station found. Please check the station code or name.")
            else:
                station_code = station_info[station_index][0]
    
                if "saved_station" not in st.session_state or st.session_state.saved_station != station_code:
                    st.session_state.saved_station = station_code
                    st.session_state.saved_status = randint(1, 3)
                status = st.session_state.saved_status
    
                st.write(f"Station Code: {station_code}")
                st.write(f"Station Name: {station_info[station_index][1]}")
                st.write(f"Last Trip: {station_info[station_index][4]}")
                st.write(f"Train Status: {train_status[status - 1]}")
    
                if station_code == "YL13":
                    st.warning("This is the last station. No trains depart from here.")
                else:
                    current_time = st.time_input("Enter current time (HH:MM): ")
                    current_minutes = current_time.hour * 60 + current_time.minute
                    
                    first_trip = station_hours[station_index - shift][0]
                    last_trip = station_hours[station_index - shift][1]
                    first_minutes = int(first_trip[0:first_trip.index(":")]) * 60 + int(first_trip[first_trip.index(":")+1:])
                    last_minutes = int(last_trip[0:last_trip.index(":")]) * 60 + int(last_trip[last_trip.index(":")+1:])
    
                    if current_minutes < first_minutes:
                        st.warning(f"Service has not started yet. First trip is at {station_info[station_index][3]}.")
                    elif current_minutes <= last_minutes:
                        st.success("You can still catch the last trip.")
                        if status == 2:
                            st.info("Trains may be slightly delayed.")
                        elif status == 3:
                            st.info("The last trip may be adjusted. Please go to the station early.")
                    else:
                        st.error(f"Sorry, the last trip at {station_info[station_index][4]} has already left.")
