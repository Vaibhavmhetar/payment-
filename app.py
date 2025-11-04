import streamlit as st

# Page config
st.set_page_config(page_title="Peer-to-Peer Payment Splitter", layout="wide")

# Initialize session state
if "participants" not in st.session_state:
    st.session_state.participants = []

# Sidebar input
st.sidebar.header("Add Participant")
name = st.sidebar.text_input("Name")
contribution = st.sidebar.text_input("Contribution")

if st.sidebar.button("Add"):
    if not name or not contribution:
        st.sidebar.error("Please fill in both fields.")
    elif not contribution.replace('.', '', 1).isdigit():
        st.sidebar.error("Contribution must be a number.")
    else:
        st.session_state.participants.append({
            "name": name,
            "contribution": float(contribution)
        })
        st.sidebar.success(f"{name} added!")

# Main display
st.title("💳 Peer-to-Peer Payment Splitter")
st.subheader("Participants & Contributions")

if st.session_state.participants:
    total_paid = sum(p["contribution"] for p in st.session_state.participants)
    num_people = len(st.session_state.participants)
    split_amount = round(total_paid / num_people, 2)

    st.write(f"**Total Paid:** ₹{total_paid}")
    st.write(f"**Split Per Person:** ₹{split_amount}")

    st.markdown("### 💰 Settlement Summary")
    for p in st.session_state.participants:
        balance = round(p["contribution"] - split_amount, 2)
        if balance > 0:
            st.success(f"{p['name']} should receive ₹{balance}")
        elif balance < 0:
            st.error(f"{p['name']} owes ₹{abs(balance)}")
        else:
            st.info(f"{p['name']} is settled up.")
else:
    st.info("No participants added yet.")
