import streamlit as st

# Mock data for latest courses (based on typical structure: title, description, duration, price, category, link)
# In a real app, this could be fetched from an API or database. Replace with actual data if available.
courses = [
    {
        "title": "Introduction to Artificial Intelligence",
        "description": "A beginner-friendly course covering the fundamentals of AI, including machine learning basics and neural networks.",
        "duration": "8 weeks",
        "price": "$299",
        "category": "AI",
        "link": "https://aicdtraining.com/course/ai-intro"
    },
    {
        "title": "Advanced Machine Learning Techniques",
        "description": "Dive deep into supervised and unsupervised learning, with hands-on projects using Python and TensorFlow.",
        "duration": "12 weeks",
        "price": "$499",
        "category": "Machine Learning",
        "link": "https://aicdtraining.com/course/ml-advanced"
    },
    {
        "title": "Data Science with Python",
        "description": "Learn data analysis, visualization, and predictive modeling using Pandas, NumPy, and Scikit-learn.",
        "duration": "10 weeks",
        "price": "$399",
        "category": "Data Science",
        "link": "https://aicdtraining.com/course/ds-python"
    },
    {
        "title": "Cloud Computing for AI",
        "description": "Explore deploying AI models on cloud platforms like AWS and Azure, with focus on scalability.",
        "duration": "6 weeks",
        "price": "$249",
        "category": "AI",
        "link": "https://aicdtraining.com/course/cloud-ai"
    }
]

# Streamlit app title and sidebar
st.title("Latest Courses - AICD Training")
st.write("Discover our newest courses in AI, Machine Learning, and Data Science.")

# Sidebar for filters
st.sidebar.header("Filters")
selected_category = st.sidebar.selectbox("Category", ["All", "AI", "Machine Learning", "Data Science"])

# Filter courses based on selection
filtered_courses = [course for course in courses if selected_category == "All" or course["category"] == selected_category]

# Display courses in columns (mimicking a grid layout)
if filtered_courses:
    cols = st.columns(2)  # 2-column grid for course cards
    for idx, course in enumerate(filtered_courses):
        with cols[idx % 2]:
            st.subheader(course["title"])
            st.write(course["description"])
            st.write(f"**Duration:** {course['duration']}")
            st.write(f"**Price:** {course['price']}")
            if st.button(f"Enroll Now - {course['title'][:20]}...", key=f"enroll_{idx}"):
                st.success(f"Enrollment successful for {course['title']}!")
            st.write(f"[View Details]({course['link']})")
else:
    st.info("No courses found in the selected category.")

# Footer
st.markdown("---")
st.write("© 2025 AICD Training. All rights reserved.")