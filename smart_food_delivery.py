import streamlit as st
import math
import random
import time

# Page Setup
st.set_page_config(page_title="Smart Food Delivery", page_icon="🍽️", layout="wide")

# Location Data
locations_map = {
    "MP Nagar": (23.2332, 77.4343),
    "Arera Colony": (23.2036, 77.4332),
    "Kolar Road": (23.1815, 77.4093),
    "Bairagarh": (23.2757, 77.3486),
    "Govindpura": (23.2530, 77.4645),
    "VIP Road": (23.2650, 77.4000)
}

# Restaurant Data
food_places = [
    {
        "name": "Manohar Dairy",
        "coords": (23.2325, 77.4340),
        "menu": [
            {"name": "Chole Bhature", "time": 15, "icon": "🍛"},
            {"name": "Dosa", "time": 12, "icon": "🥞"},
            {"name": "Rasmalai", "time": 5, "icon": "🍮"}
        ]
    },
    {
        "name": "Zam Zam",
        "coords": (23.2650, 77.4000),
        "menu": [
            {"name": "Biryani", "time": 25, "icon": "🍗"},
            {"name": "Kebab", "time": 20, "icon": "🍢"},
            {"name": "Tandoori", "time": 30, "icon": "🍗"}
        ]
    },
    {
        "name": "Sharma Vishnu",
        "coords": (23.2050, 77.4200),
        "menu": [
            {"name": "Pav Bhaji", "time": 15, "icon": "🍞"},
            {"name": "Noodles", "time": 12, "icon": "🍜"},
            {"name": "Pulao", "time": 18, "icon": "🥘"}
        ]
    }
]

# Distance Formula
def get_distance(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2
    return round(R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a)), 2)

# Basic Styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(120deg, #1e3c72, #2a5298);
    color: white;
}
.stButton > button {
    background: #ff4b2b;
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.title("🍽️ Smart Delivery System")
st.write("Find fastest food delivery in your area")

col1, col2 = st.columns(2)

# LEFT SIDE
with col1:
    user_area = st.selectbox("Choose Location", list(locations_map.keys()))
    u_lat, u_lon = locations_map[user_area]

    available = []
    for place in food_places:
        d = get_distance(u_lat, u_lon, place['coords'][0], place['coords'][1])
        if d <= 20:
            temp = place.copy()
            temp['dist'] = d
            available.append(temp)

    if not available:
        st.error("No nearby restaurants")
        st.stop()

    selected_place = st.selectbox(
        "Select Restaurant",
        range(len(available)),
        format_func=lambda i: f"{available[i]['name']} ({available[i]['dist']} km)"
    )

    chosen_restaurant = available[selected_place]

    selected_food = st.selectbox(
        "Select Food",
        range(len(chosen_restaurant['menu'])),
        format_func=lambda i: f"{chosen_restaurant['menu'][i]['icon']} {chosen_restaurant['menu'][i]['name']}"
    )

    food_item = chosen_restaurant['menu'][selected_food]

# RIGHT SIDE
with col2:
    if st.button("Calculate Delivery Time"):
        with st.spinner("Calculating best route..."):
            time.sleep(2)

            traffic = random.choice(['Low', 'Medium', 'High'])

            speed = 25
            if traffic == 'High':
                speed = 12
            elif traffic == 'Low':
                speed = 40

            distance = chosen_restaurant['dist']
            prep_time = food_item['time']

            travel_time = (distance / speed) * 60
            buffer = random.uniform(2, 6)

            total_time = prep_time + travel_time + buffer

            st.success(f"Delivery Time: {round(total_time)} minutes")

            c1, c2, c3 = st.columns(3)
            c1.metric("Traffic", traffic)
            c2.metric("Distance", f"{distance} km")
            c3.metric("Prep Time", f"{prep_time} min")
