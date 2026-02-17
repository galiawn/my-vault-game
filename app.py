import streamlit as st

st.set_page_config(page_title="כספת מאובטחת", page_icon="🔒")

if 'revealed' not in st.session_state:
    st.session_state.revealed = False

st.markdown("<h1 style='text-align: center;'>🔒 SYSTEM SECURE</h1>", unsafe_allow_html=True)

if not st.session_state.revealed:
    user_input = st.text_input("ENTER COMMAND:", key="vault_input")
    if user_input == "סיים את המשחק":
        st.session_state.revealed = True
        st.rerun()
    elif user_input:
        st.error("ACCESS DENIED: סירוב מוחלט.")
else:
    st.markdown("<h1 style='text-align: center; color: #00ff00; font-size: 100px;'>1234</h1>", unsafe_allow_html=True)
    if st.button("LOCK"):
        st.session_state.revealed = False
        st.rerun()
