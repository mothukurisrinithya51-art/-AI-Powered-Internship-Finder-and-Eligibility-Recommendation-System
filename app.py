
import streamlit as st
import pandas as pd
import plotly.express as px
import fitz
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

st.set_page_config(
    page_title="AI Career Guidance",
    page_icon="🎓",
    layout="wide"
)

# Page styling
st.title("🎓 AI-Powered Career Guidance Platform")
st.write("Discover your career path and analyze your skill gaps.")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "Home",
        "Student Profile",
        "Resume Analysis",
        "Career Guidance",
        "Skill Gap Analysis",
        "Learning Roadmap"
    ]
)

# Skill database
career_skills = {
    "Python Developer": [
        "Python", "SQL", "Git", "Django", "APIs"
    ],
    "Data Scientist": [
        "Python", "SQL", "Statistics", "Machine Learning",
        "Pandas", "NumPy"
    ],
    "Machine Learning Engineer": [
        "Python", "Statistics", "Machine Learning",
        "Deep Learning", "NumPy", "Pandas"
    ],
    "Web Developer": [
        "HTML", "CSS", "JavaScript", "React", "SQL"
    ],
    "Data Analyst": [
        "Python", "SQL", "Excel", "Power BI", "Statistics"
    ]
}

# Session storage
if "skills" not in st.session_state:
    st.session_state.skills = []

if "student_name" not in st.session_state:
    st.session_state.student_name = ""

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""


# HOME PAGE
if page == "Home":

    st.header("Welcome to Your Career Journey!")

    col1, col2, col3 = st.columns(3)

    col1.metric("Career Paths", len(career_skills))
    col2.metric("Your Skills", len(st.session_state.skills))
    col3.metric("Platform", "AI Powered")

    st.markdown("""
    ### What can this platform do?

    - Analyze your resume.
    - Identify your technical skills.
    - Recommend suitable careers.
    - Find missing skills.
    - Generate a learning roadmap.

    **Start by entering your student profile!**
    """)


# STUDENT PROFILE
elif page == "Student Profile":

    st.header("Student Profile")

    with st.form("profile_form"):

        name = st.text_input("Student Name")
        education = st.text_input("Education")
        branch = st.text_input("Branch")
        interests = st.text_input("Career Interests")

        skills = st.multiselect(
            "Select Your Skills",
            [
                "Python", "Java", "C", "C++",
                "HTML", "CSS", "JavaScript",
                "SQL", "Excel", "Power BI",
                "Machine Learning", "Deep Learning",
                "Statistics", "Pandas", "NumPy",
                "React", "Django", "Git", "APIs"
            ]
        )

        submitted = st.form_submit_button("Save Profile")

        if submitted:
            st.session_state.student_name = name
            st.session_state.education = education
            st.session_state.branch = branch
            st.session_state.interests = interests
            st.session_state.skills = skills

            st.success("Profile saved successfully!")


# RESUME ANALYSIS
elif page == "Resume Analysis":

    st.header("Resume Upload and Analysis")

    uploaded_file = st.file_uploader(
        "Upload your resume (PDF)",
        type=["pdf"]
    )

    if uploaded_file is not None:

        if st.button("Analyze Resume"):

            document = fitz.open(
                stream=uploaded_file.getvalue(),
                filetype="pdf"
            )

            resume_text = ""

            for page_number in document:
                resume_text += page_number.get_text()

            st.session_state.resume_text = resume_text

            known_skills = [
                "Python", "Java", "C++", "HTML", "CSS",
                "JavaScript", "SQL", "Excel", "Power BI",
                "Machine Learning", "Deep Learning",
                "Statistics", "Pandas", "NumPy",
                "React", "Django", "Git", "APIs"
            ]

            found_skills = []

            resume_lower = resume_text.lower()

            for skill in known_skills:
                if skill.lower() in resume_lower:
                    found_skills.append(skill)

            st.session_state.skills = list(
                set(st.session_state.skills + found_skills)
            )

            st.success("Resume analyzed successfully!")

            st.subheader("Skills identified")

            if found_skills:
                st.write(", ".join(found_skills))
            else:
                st.warning("No matching skills found.")

            with st.expander("View extracted resume text"):
                st.text(resume_text[:5000])


# CAREER GUIDANCE
elif page == "Career Guidance":

    st.header("AI Career Recommendations")

    if st.button("Generate Career Recommendations"):

        if not st.session_state.skills:
            st.warning("Please enter your skills or upload your resume.")

        else:

            api_key = os.getenv("GEMINI_API_KEY")

            if not api_key:
                st.error("Please add your Gemini API key in the .env file.")

            else:
                try:
                    client = genai.Client(api_key=api_key)

                    prompt = f"""
                    You are an expert career guidance assistant.

                    Student skills: {st.session_state.skills}
                    Education: {st.session_state.get('education', 'Not provided')}
                    Interests: {st.session_state.get('interests', 'Not provided')}

                    Recommend 3 suitable career paths.

                    For each career explain:
                    1. Career name
                    2. Why it is suitable
                    3. Required skills
                    4. Beginner learning advice

                    Give a clear and structured answer.
                    """

                    with st.spinner("AI is analyzing your profile..."):

                        response = client.models.generate_content(
                            model="gemini-2.5-flash",
                            contents=prompt
                        )

                    st.subheader("Your Career Recommendations")
                    st.write(response.text)

                except Exception as error:
                    st.error(f"AI error: {error}")


# SKILL GAP ANALYSIS
elif page == "Skill Gap Analysis":

    st.header("Skill Gap Analysis")

    selected_career = st.selectbox(
        "Choose Your Target Career",
        list(career_skills.keys())
    )

    required_skills = career_skills[selected_career]

    student_skills = st.session_state.skills

    matching_skills = [
        skill for skill in required_skills
        if skill in student_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in student_skills
    ]

    if st.button("Analyze Skill Gap"):

        st.subheader("Your Analysis")

        col1, col2 = st.columns(2)

        col1.metric("Matching Skills", len(matching_skills))
        col2.metric("Missing Skills", len(missing_skills))

        readiness = (
            len(matching_skills) / len(required_skills)
        ) * 100

        st.metric("Skill Coverage", f"{readiness:.1f}%")

        st.progress(int(readiness))

        st.write("### Existing Skills")
        st.write(matching_skills if matching_skills else "None")

        st.write("### Skills You Need to Learn")
        st.write(missing_skills if missing_skills else "No missing skills!")

        chart_data = pd.DataFrame({
            "Category": ["Matching Skills", "Missing Skills"],
            "Count": [len(matching_skills), len(missing_skills)]
        })

        fig = px.pie(
            chart_data,
            names="Category",
            values="Count",
            title="Skill Gap Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)


# LEARNING ROADMAP
elif page == "Learning Roadmap":

    st.header("Personalized Learning Roadmap")

    target = st.selectbox(
        "Select Your Target Career",
        list(career_skills.keys())
    )

    required = career_skills[target]

    missing = [
        skill for skill in required
        if skill not in st.session_state.skills
    ]

    st.subheader("Your Learning Plan")

    if not missing:
        st.success("You have all the listed skills for this career!")
    else:
        for index, skill in enumerate(missing, start=1):
            st.markdown(f"**Week {index}: {skill}**")
            st.checkbox(
                f"Complete learning {skill}",
                key=f"roadmap_{target}_{skill}"
            )

    st.info(
        "This is a suggested learning sequence. "
        "Actual progress depends on your practice and assessment."
    )
