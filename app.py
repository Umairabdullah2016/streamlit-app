import hmac
import json
from pathlib import Path
import streamlit as st


def check_password() -> bool:
    """Return True if the user entered the password stored in st.secrets."""
    if st.session_state.get("authenticated", False):
        return True

    expected_password = st.secrets.get("app_password", "")
    if not expected_password:
        st.error("Missing `app_password` in Streamlit Secrets.")
        st.stop()

    with st.form("password_form"):
        entered_password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Unlock")

    if submitted:
        if hmac.compare_digest(entered_password, expected_password):
            st.session_state["authenticated"] = True
            st.rerun()
        else:
            st.error("Incorrect password.")

    return False


st.set_page_config(page_title="Windows VNC Stream", page_icon="🖥️")

if not check_password():
    st.stop()

st.title("Windows VNC Stream")

url_file = Path("vnc_url.json")
if url_file.exists():
    data = json.loads(url_file.read_text(encoding="utf-8"))
    vnc_url = data.get("vnc_url", "")
    if vnc_url:
        st.link_button("Open VNC Stream", vnc_url)
        st.code(vnc_url, language="text")
    else:
        st.warning("URL file is empty.")
else:
    st.info("Waiting for VNC stream URL...")
