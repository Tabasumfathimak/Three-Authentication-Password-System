import json
import random
import os
import sys
import streamlit as st


# ----------------------------
# LOAD USER DATA SAFELY
# ----------------------------

try:
    # Get absolute path of current file directory
    base_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(base_dir, "users.json")

    with open(file_path, "r") as file:
        users = json.load(file)

except FileNotFoundError:
    st.error("Error: users.json file not found!")
    st.stop()

except json.JSONDecodeError:
    st.error("Error: users.json file is empty or invalid format!")
    st.stop()


# ----------------------------
# INITIALIZE SESSION STATE
# ----------------------------

if 'level' not in st.session_state:
    st.session_state.level = 1
if 'username' not in st.session_state:
    st.session_state.username = None
if 'otp' not in st.session_state:
    st.session_state.otp = None


# ----------------------------
# LEVEL 1: USERNAME & PASSWORD
# ----------------------------

def level1():
    st.header("LEVEL 1: Username & Password Verification")

    username = st.text_input("Enter Username:", key="username_input")
    password = st.text_input("Enter Password:", type="password", key="password_input")

    if st.button("Submit Level 1"):
        if username in users and users[username]["password"] == password:
            st.success("Level 1 Passed ✅")
            st.session_state.username = username
            st.session_state.level = 2
            st.rerun()
        else:
            st.error("Invalid Username or Password ❌")


# ----------------------------
# LEVEL 2: SECURITY QUESTION
# ----------------------------

def level2():
    st.header("LEVEL 2: Security Question Verification")

    username = st.session_state.username
    question = users[username]["security_question"]
    correct_answer = users[username]["security_answer"]

    st.write(f"Security Question: {question}")
    answer = st.text_input("Your Answer:", key="answer_input")

    if st.button("Submit Level 2"):
        if answer.lower() == correct_answer.lower():
            st.success("Level 2 Passed ✅")
            st.session_state.level = 3
            st.rerun()
        else:
            st.error("Wrong Security Answer ❌")


# ----------------------------
# LEVEL 3: OTP VERIFICATION
# ----------------------------

def level3():
    st.header("LEVEL 3: OTP Verification")

    if st.session_state.otp is None:
        st.session_state.otp = random.randint(1000, 9999)

    st.write(f"Generated OTP: {st.session_state.otp}")  # For demo purpose

    user_otp = st.text_input("Enter OTP:", key="otp_input")

    if st.button("Submit Level 3"):
        try:
            user_otp_int = int(user_otp)
        except ValueError:
            st.error("Invalid OTP format ❌")
            return

        if user_otp_int == st.session_state.otp:
            st.success("Level 3 Passed ✅")
            st.session_state.level = 4  # Success level
            st.rerun()
        else:
            st.error("Incorrect OTP ❌")


# ----------------------------
# SUCCESS PAGE
# ----------------------------

def success():
    st.header("🎉 ACCESS GRANTED 🎉")
    st.balloons()


# ----------------------------
# MAIN PROGRAM
# ----------------------------

def main():
    st.title("THREE LEVEL PASSWORD SYSTEM")

    if st.session_state.level == 1:
        level1()
    elif st.session_state.level == 2:
        level2()
    elif st.session_state.level == 3:
        level3()
    elif st.session_state.level == 4:
        success()


if __name__ == "__main__":
    main()