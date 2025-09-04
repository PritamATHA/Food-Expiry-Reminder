import streamlit as st
import datetime
import os
from pync import Notifier  # macOS notifications

DATA_FILE = "food_data.txt"

# Load existing food items from file
def load_data():
    food_list = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            for line in file:
                name, date_str = line.strip().split("|")
                expiry_date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
                food_list.append((name, expiry_date))
    return food_list

# Save food items to file
def save_data(food_list):
    with open(DATA_FILE, "w") as file:
        for name, expiry_date in food_list:
            file.write(f"{name}|{expiry_date}\n")

# Function to send macOS desktop notification using pync
def send_notification(title, message):
    Notifier.notify(message, title=title)

# Main App
st.title("Food Expiry Reminder")

food_list = load_data()

# Add new food item
st.subheader("Add New Food Item")
food_name = st.text_input("Food Name")
expiry_date = st.date_input("Expiry Date", min_value=datetime.date.today())

if st.button("Add Item"):
    if food_name.strip() != "":
        food_list.append((food_name, expiry_date))
        save_data(food_list)
        st.success(f"Added {food_name} (Expiry: {expiry_date})")
        send_notification("New Item Added", f"{food_name} (Expires: {expiry_date})")
    else:
        st.error("Please enter a valid food name.")

# Display items and send notifications
st.subheader("Your Food Items")
today = datetime.date.today()
for name, exp_date in food_list:
    days_left = (exp_date - today).days
    if days_left < 0:
        msg = f"{name} expired on {exp_date}"
        st.error(msg)
        send_notification("Food Expiry Alert!", msg)
    elif days_left <= 3:
        msg = f"{name} expires in {days_left} day(s) ({exp_date})"
        st.warning(msg)
        send_notification("Food Expiry Alert!", msg)
    else:
        st.success(f"{name} - {days_left} days left ({exp_date})")