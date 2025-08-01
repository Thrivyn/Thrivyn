import streamlit as st
from report_generator import generate_report
import uuid
import os

def run(username, scenario):
    st.subheader("Your Task")

    if not isinstance(scenario, dict) or "title" not in scenario:
        st.error("⚠️ Task data missing or corrupted.")
        st.stop()

    st.markdown(f"**Task:** {scenario['title']}")
    st.markdown(f"**Client:** {scenario['client']}")
    st.info(scenario['instructions'])

    st.markdown("### Submit Delivered Work")
    task_description = st.text_area("Describe what you did")
    uploaded_image = st.file_uploader("Upload Screenshot", type=["jpg", "png"])

    if st.button("Generate PDF Report"):
        if task_description and uploaded_image:
            filename = f"{username}_{uuid.uuid4().hex}.pdf"
            image_path = f"temp_image_{uuid.uuid4().hex}.png"
            with open(image_path, "wb") as f:
                f.write(uploaded_image.read())

            pdf_path = generate_report(username, task_description, image_path, filename)
            st.success("Report generated successfully!")
            with open(pdf_path, "rb") as f:
                st.download_button("Download Report", f, file_name=pdf_path)
            os.remove(image_path)
        else:
            st.error("Please describe your work and upload an image.")
