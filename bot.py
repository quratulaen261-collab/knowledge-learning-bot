import streamlit as st
import pandas as pd
import os

st.title("KNOWLEDGE LEARNING BOT")
name = st.text_input("Enter your name:")

if st.button("Submit"):
    if name:
        st.success(f"Hello, {name}! Your response has been submitted.")
    else:
        st.warning("Please enter your name before submitting.")

# File paths
csv_path = "C:\\Users\\SAKHAWAT\\Downloads\\knowledge learning bot\\knowledge.csv"
learned_path = "C:\\Users\\SAKHAWAT\\Downloads\\knowledge learning bot\\learned_data.csv"

# Load static knowledge
try:
    df = pd.read_csv(csv_path)
    df.dropna(inplace=True)
    knowledge = dict(zip(df['keyword'].str.lower(), df['response']))
    st.success("Knowledge data successfully loaded.")
except FileNotFoundError:
    st.error("Main knowledge CSV file not found.")
    knowledge = {}

# Create learned_data.csv if not exist or is empty
if not os.path.exists(learned_path) or os.path.getsize(learned_path) == 0:
    pd.DataFrame(columns=["keyword", "response"]).to_csv(learned_path, index=False)

# Load learned data
learned_df = pd.read_csv(learned_path)
learned_df.dropna(inplace=True)
learned_data = dict(zip(learned_df['keyword'].str.lower(), learned_df['response']))

# User input for question
user_input = st.text_input("Ask me anything:").lower()

if user_input:
    matched = False

    # Check in static knowledge
    for keyword in knowledge:
        if keyword in user_input:
            st.write(knowledge[keyword])
            matched = True
            break

    # Check in learned knowledge
    if not matched:
        for keyword in learned_data:
            if keyword in user_input:
                st.write(learned_data[keyword])
                matched = True
                break

    # Ask user to teach new answer
    if not matched:
        st.warning("Sorry, I don't have an answer for that.")
        new_answer = st.text_input("Please provide the correct answer:")
        if st.button("Teach Bot"):
            if new_answer:
                st.success("Thank you! I have learned the answer.")
                # Append new QA to learned_data.csv
                new_row = pd.DataFrame([[user_input, new_answer]], columns=["keyword", "response"])
                new_row.to_csv(learned_path, mode='a', header=False, index=False)
            else:
                st.warning("Answer cannot be empty.")



