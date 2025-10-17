import streamlit as st
import pdfplumber
import openai
import io

# Set your OpenAI API key (add as a secret in Streamlit Cloud settings, not here in plain text)
openai.api_key = st.secrets["OPENAI_API_KEY"]

st.title("🧪 Lab Report Assistant")
st.write("Upload a lab PDF and get a patient-friendly report.")

# Upload PDF
uploaded_file = st.file_uploader("Upload Lab Report", type=["pdf"])

if uploaded_file:
    # Extract text from PDF
    with pdfplumber.open(uploaded_file) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text() + "\n"

    st.subheader("📄 Extracted Lab Text (raw)")
    st.text_area("Raw Output", text[:1500], height=200)

    # Generate interpretation using GPT
    if st.button("Generate Patient Report"):
        with st.spinner("Analyzing labs..."):
            prompt = f"""
            You are a medical assistant. Interpret these labs for a patient in plain language.
            Highlight abnormal values, explain what they mean, and give lifestyle-based recommendations.
            Labs:\n{text}
            """
            response = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=800
            )
            report = response.choices[0].message["content"]

        st.subheader("📑 Patient-Friendly Report")
        st.write(report)
