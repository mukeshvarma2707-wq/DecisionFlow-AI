import sys
import os
import pandas as pd
import streamlit as st

# Allow importing backend modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.app import process_input


st.title("AI Meeting Decision Extractor")

st.write("Upload meeting audio or paste a transcript to extract decisions and action items.")

# Upload audio
audio_file = st.file_uploader("Upload meeting audio", type=["mp3", "wav", "m4a"])

# Text input
text_input = st.text_area("Or paste transcript")


if st.button("Analyze Meeting"):

    transcript, result = process_input(audio_file, text_input)

    st.success("Meeting insights extracted successfully!")

    # Show transcript
    st.subheader("Transcript")
    st.write(transcript)

    # Show decisions
    st.subheader("Decisions")

    if result.get("decisions"):
        for d in result["decisions"]:
            st.write("•", d)
    else:
        st.write("No decisions detected.")

    # Show action items
    st.subheader("Action Items")

    if result.get("action_items"):
        tasks_df = pd.DataFrame(result["action_items"])
        st.table(tasks_df)
    else:
        st.write("No action items detected.")