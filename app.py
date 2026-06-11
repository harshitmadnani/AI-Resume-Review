import streamlit as st
import tempfile
import json

from graph.graph import graph
from components.hero import show_hero
from components.ats_section import show_ats_score

# Helper Function
def save_uploaded_file(uploaded_file):

    temp_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    )

    temp_file.write(uploaded_file.getvalue())

    return temp_file.name


st.set_page_config(
    page_title="Elevate",
    page_icon="📄",
    layout="wide"
)

# Load CSS
with open("style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

show_hero()

# Upload Section
st.markdown("### Upload Resume")

uploaded_file = st.file_uploader(
    "",
    type=["pdf"],
    label_visibility="collapsed"
)

if uploaded_file:

    st.success("Resume uploaded successfully.")

    analyze = st.button(
        "Analyze Resume",
        use_container_width=True
    )

    if analyze:

        pdf_path = save_uploaded_file(uploaded_file)

        with st.spinner("AI agents are analyzing your resume..."):

            try:

                result = graph.invoke(
                    {
                        "pdf_path": pdf_path,
                        "resume_text": "",
                        "cleaned_resume_text": "",
                        "analysis": "",
                        "ats_report": "",
                        "interview_questions": "",
                        "final_report": "",
                        "pii_report": ""
                    }
                )

            except ValueError as e:

                error_msg = str(e)

                if "No meaningful text extracted" in error_msg:

                    st.error(
                        """
                        📄 No readable text found in the PDF.

                        Possible reasons:
                        • Scanned PDF
                        • Empty PDF
                        • Image-based resume

                        Please upload a text-based PDF.
                        """
                    )

                elif "Prompt Injection" in error_msg:

                    st.warning(
                        """
                        🛡️ Security validation failed.

                        Suspicious instructions were detected in the uploaded document.
                        """
                    )

                else:

                    st.error(f"❌ {error_msg}")

                st.stop()

            except Exception as e:

                print("UNEXPECTED ERROR:", e)

                st.error(
                    """
                    ⚠️ Something went wrong while analyzing the resume.

                    Please try again with another PDF.
                    """
                )

                st.stop()

        st.success("Analysis Complete!")

        analysis = json.loads(result["analysis"])
        ats = json.loads(result["ats_report"])

        # ATS Score
        show_ats_score(ats["ats_score"])

        st.markdown("---")

        # Two Column Layout
        col1, col2 = st.columns(2)

        with col1:

            st.markdown("## 💪 Strengths")

            for item in analysis["strengths"]:
                st.success(item)

            st.markdown("## 🚀 Missing Skills")

            for item in analysis["missing_skills"]:
                st.warning(item)

        with col2:

            st.markdown("## ⚠️ Weaknesses")

            for item in analysis["weaknesses"]:
                st.error(item)

            st.markdown("## 📈 ATS Suggestions")

            for item in ats["suggestions"]:
                st.info(item)

        st.markdown("---")

        st.markdown("## 📝 Overall Assessment")
        st.write(analysis["overall_assessment"])

        st.markdown("---")

        st.markdown("## 🔍 Missing Keywords")

        for keyword in ats["missing_keywords"]:
            st.markdown(f"• {keyword}")

        st.download_button(
            "📥 Download Full Report",
            result["final_report"],
            file_name="resume_report.txt"
        )