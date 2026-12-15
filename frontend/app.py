
import streamlit as st
from io import BytesIO
from xml.sax.saxutils import escape
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from docx import Document

# Page Settings
st.set_page_config(
    page_title="Student Profile Generator",
    page_icon="🎓",
    layout="centered"
)

# Project Title
st.title("🎓 Student Personal Profile Generator")
st.write(
    "Create a professional student profile "
    "by entering your personal and educational details."
)

st.divider()

# 1. Personal Information
st.header("1. Personal Information")

name = st.text_input("Full Name *")
dob = st.date_input(
    "Date of Birth",
    value=None,
    min_value=None
)
gender = st.selectbox(
    "Gender",
    ["Select", "Male", "Female", "Other"]
)
email = st.text_input("Email Address *")
mobile = st.text_input("Mobile Number")
address = st.text_area("Address")

# 2. Student Category
st.header("2. Educational Details")

category = st.selectbox(
    "Student Category",
    ["School Student", "College Student"]
)

if category == "School Student":

    institution = st.text_input("School Name *")

    qualification = st.selectbox(
        "Current Class",
        ["6th", "7th", "8th", "9th",
         "10th", "11th", "12th"]
    )

    department = st.selectbox(
        "Group",
        ["Not Applicable", "Computer Science",
         "Biology", "Commerce", "Arts", "Other"]
    )

else:

    institution = st.text_input("College Name *")

    qualification = st.selectbox(
        "Degree",
        ["B.A.", "B.Sc.", "B.Com.", "BCA",
         "BBA", "B.E.", "B.Tech.", "M.A.",
         "M.Sc.", "MBA", "Other"]
    )

    department = st.text_input("Department")

academic_year = st.text_input("Academic Year")
marks = st.text_input("Marks / Percentage")

# 3. Skills and Interests
st.header("3. Skills and Interests")

technical_skills = st.text_area(
    "Technical Skills",
    placeholder="Example: Python, HTML, CSS"
)

soft_skills = st.text_area(
    "Soft Skills",
    placeholder="Example: Communication, Teamwork"
)

languages = st.text_input("Languages Known")
hobbies = st.text_area("Hobbies")
strengths = st.text_area("Personal Strengths")

# 4. Career and Achievements
st.header("4. Career and Achievements")

career_objective = st.text_area("Career Objective")
projects = st.text_area("Projects")
certifications = st.text_area("Certifications")
achievements = st.text_area("Awards and Achievements")

st.divider()

# Collect Profile Details
def create_profile():

    return {
        "STUDENT PERSONAL PROFILE": "",
        "Name": name,
        "Date of Birth": str(dob),
        "Gender": gender,
        "Email": email,
        "Mobile": mobile,
        "Address": address,
        "Student Category": category,
        "Institution": institution,
        "Class / Degree": qualification,
        "Department / Group": department,
        "Academic Year": academic_year,
        "Marks / Percentage": marks,
        "Career Objective": career_objective,
        "Technical Skills": technical_skills,
        "Soft Skills": soft_skills,
        "Languages Known": languages,
        "Hobbies": hobbies,
        "Personal Strengths": strengths,
        "Projects": projects,
        "Certifications": certifications,
        "Achievements": achievements
    }


# Create Text File
def create_txt(profile):

    content = "STUDENT PERSONAL PROFILE\n"
    content += "=" * 40 + "\n\n"

    for key, value in profile.items():
        if key != "STUDENT PERSONAL PROFILE":
            content += f"{key}: {value}\n\n"

    return content.encode("utf-8")


# Create PDF File
def create_pdf(profile):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()
    story = []

    story.append(
        Paragraph(
            "<b>STUDENT PERSONAL PROFILE</b>",
            styles["Title"]
        )
    )

    story.append(Spacer(1, 20))

    for key, value in profile.items():

        if key == "STUDENT PERSONAL PROFILE":
            continue

        safe_key = escape(str(key))
        safe_value = escape(str(value)).replace(
            "\n", "<br/>"
        )

        story.append(
            Paragraph(
                f"<b>{safe_key}</b>",
                styles["Heading3"]
            )
        )

        story.append(
            Paragraph(
                safe_value if safe_value else "Not provided",
                styles["BodyText"]
            )
        )

        story.append(Spacer(1, 10))

    document.build(story)
    buffer.seek(0)

    return buffer.getvalue()


# Create Word File
def create_docx(profile):

    document = Document()

    document.add_heading(
        "STUDENT PERSONAL PROFILE",
        level=0
    )

    for key, value in profile.items():

        if key == "STUDENT PERSONAL PROFILE":
            continue

        document.add_heading(key, level=2)
        document.add_paragraph(
            str(value) if value else "Not provided"
        )

    buffer = BytesIO()
    document.save(buffer)
    buffer.seek(0)

    return buffer.getvalue()


# Generate Profile
if st.button("Generate Student Profile"):

    if not name.strip():
        st.error("Please enter your Full Name.")

    elif not institution.strip():
        st.error("Please enter your School / College Name.")

    elif not email.strip():
        st.error("Please enter your Email Address.")

    elif "@" not in email or "." not in email:
        st.error("Please enter a valid Email Address.")

    else:
        st.session_state["profile"] = create_profile()
        st.success("Student Profile Generated Successfully!")


# Profile Preview and Downloads
if "profile" in st.session_state:

    profile = st.session_state["profile"]

    st.divider()
    st.header("5. Profile Preview")

    for key, value in profile.items():

        if key != "STUDENT PERSONAL PROFILE":
            st.markdown(f"**{key}:** {value or 'Not provided'}")

    st.divider()
    st.header("6. Download Your Profile")

    txt_data = create_txt(profile)
    pdf_data = create_pdf(profile)
    docx_data = create_docx(profile)

    st.download_button(
        "📄 Download PDF",
        data=pdf_data,
        file_name="Student_Profile.pdf",
        mime="application/pdf"
    )

    st.download_button(
        "📝 Download Word Document",
        data=docx_data,
        file_name="Student_Profile.docx",
        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )

    st.download_button(
        "📃 Download Text File",
        data=txt_data,
        file_name="Student_Profile.txt",
        mime="text/plain"
    )

st.divider()

st.caption(
    "Student Personal Profile Generator | "
    "Developed using Python and Streamlit"
)
