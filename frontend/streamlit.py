import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000/api/analyze"


st.set_page_config(
    page_title="Legal Document Intelligence",
    page_icon="⚖️",
    layout="wide"
)


st.title("⚖️ Legal Document Intelligence")

st.write(
    "Upload a legal PDF or image to extract and analyze its contents."
)


uploaded_file = st.file_uploader(
    "Upload your document",
    type=["pdf", "png", "jpg", "jpeg"]
)


if uploaded_file:

    st.info(f"Selected file: {uploaded_file.name}")

    if st.button("Analyze Document"):

        with st.spinner("Processing your document..."):

            try:

                response = requests.post(
                    API_URL,
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            uploaded_file.type
                        )
                    },
                    timeout=600
                )

                response.raise_for_status()

                result = response.json()

                st.success("Analysis completed!")

                analysis = result["analysis"]

                col1, col2 = st.columns(2)

                with col1:

                    st.subheader("Case Information")

                    st.write(
                        "Case Number:",
                        analysis["case_number"]
                    )

                    st.write(
                        "Court:",
                        analysis["court_name"]
                    )

                    st.write(
                        "Judge:",
                        analysis["judge_name"]
                    )

                    st.write(
                        "Petitioner:",
                        analysis["petitioner"]
                    )

                    st.write(
                        "Respondent:",
                        analysis["respondent"]
                    )

                    st.write(
                        "Judgment Date:",
                        analysis["judgment_date"]
                    )

                with col2:

                    st.subheader("Case Summary")

                    st.write(
                        analysis["case_summary"]
                    )

                    st.subheader("Important Points")

                    for point in analysis["important_points"]:
                        st.write(f"- {point}")

                with st.expander("View extracted text"):

                    st.text(result["extracted_text"])

                st.download_button(
                    "Download Analysis JSON",
                    data=response.text,
                    file_name="legal_analysis.json",
                    mime="application/json"
                )

                st.warning(analysis["disclaimer"])

            except requests.RequestException as error:

                st.error(f"Backend request failed: {error}")

            except Exception as error:

                st.error(f"Something went wrong: {error}")