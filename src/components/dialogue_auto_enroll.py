import streamlit as st
from src.database.config import supabase
from src.database.db import enroll_student_to_subject
import time

@st.dialog("Quick Enrollment")
def auto_enroll_dialogue(sub_code):
    student_id=st.session_state.student_data["student_id"]
    
    res=supabase.table("subjects").select("subject_id,name").eq("subject_code",sub_code).execute()
    
    if not res.data:
        st.error("Subject not found")
        if st.button("Close"):
            st.query_params.clear()
            st.rerun()
        return
    subject=res.data[0]
    
    check=supabase.table("subject_students").select("*").eq("student_id",student_id).eq("subject_id",subject["subject_id"]).execute()
    
    if check.data:
        st.info("You are already Enrolled")
        if st.button("OK"):
            st.query_params.clear()
            st.rerun()
        return
    
    st.markdown(f'Would yoy like to enroll in {subject["name"]}?')
    c1,c2=st.columns(2)
    with c1:
        if st.button("Yes"):
            enroll_student_to_subject(student_id,subject["subject_id"])
            st.success("Joined Successfully")
            st.query_params.clear()
            time.sleep(2)
            st.rerun()
    with c2:
        if st.button("NO"):
            st.query_params.clear()
            st.rerun()