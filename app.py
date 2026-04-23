import streamlit as st
import wikipedia
from gtts import gTTS
from reportlab.pdfgen import canvas
import os

st.set_page_config(page_title="AI Based Wikipedia Summary WebApp", page_icon="📚", layout="wide")

st.markdown("""
    <h1 style='text-align: center;'>📚 Wikipedia Summarizer</h1>
    <p style='text-align: center;'>Search → Summarize → Export (Audio / PDF)</p>
    <hr>
""", unsafe_allow_html=True)

if "step" not in st.session_state:
    st.session_state.step = 1
    st.session_state.results = []
    st.session_state.summary = ""

col1, col2 = st.columns([2, 1])

with col1:

    if st.session_state.step == 1:
        query = st.text_input("🔍 Enter a topic")

        if st.button("Search"):
            with st.spinner("Searching Wikipedia..."):
                try:
                    results = wikipedia.search(query)
                    if results:
                        st.session_state.results = results
                        st.session_state.step = 2
                        st.rerun()
                    else:
                        st.warning("No results found")
                except Exception as e:
                    st.error(e)

    elif st.session_state.step == 2:
        st.subheader("📌 Select a Topic")

        option = st.selectbox("Choose from results", st.session_state.results)

        if st.button("Generate Summary"):
            with st.spinner("Generating summary..."):
                try:
                    summary = wikipedia.summary(option)
                    st.session_state.summary = summary
                    st.session_state.step = 3
                    st.rerun()
                except Exception as e:
                    st.error(e)

    elif st.session_state.step == 3:
        st.subheader("📖 Summary")
        st.success("Summary generated successfully!")

        st.write(st.session_state.summary)

        st.markdown("---")

        st.subheader("📥 Export Options")

        fmt = st.radio("Choose format", ["Audio", "PDF"])
        filename = st.text_input("File name", value="summary")

        if st.button("Generate File"):
            if not filename:
                st.warning("Please enter filename")
            else:
                try:
                    summary = st.session_state.summary

                    if fmt == "Audio":
                        file_path = f"{filename}.mp3"
                        gTTS(text=summary).save(file_path)

                        with open(file_path, "rb") as f:
                            st.download_button("⬇ Download Audio", f, file_name=file_path)

                        os.remove(file_path)

                    elif fmt == "PDF":
                        file_path = f"{filename}.pdf"

                        c = canvas.Canvas(file_path)
                        text = c.beginText(50, 800)
                        text.setFont("Helvetica", 10)

                        words = summary.split()
                        line = ""

                        for word in words:
                            if len(line + word) < 90:
                                line += word + " "
                            else:
                                text.textLine(line)
                                line = word + " "

                        text.textLine(line)
                        c.drawText(text)
                        c.save()

                        with open(file_path, "rb") as f:
                            st.download_button("⬇ Download PDF", f, file_name=file_path)

                        os.remove(file_path)

                    st.success("File ready for download!")

                except Exception as e:
                    st.error(e)

        if st.button("🔄 Start Again"):
            st.session_state.step = 1
            st.session_state.results = []
            st.session_state.summary = ""
            st.rerun()

with col2:
    st.markdown("### 📊 App Info")
    st.info("""
    This app lets you:
    - Search topics from Wikipedia  
    - Generate summaries  
    - Convert to Audio or PDF  
    """)

    st.markdown("### 🚀 Built With")
    st.write("- Python")
    st.write("- Streamlit")
    st.write("- gTTS")
    st.write("- ReportLab")