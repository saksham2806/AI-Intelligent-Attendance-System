import streamlit as st
from src.database.db import create_subject

@st.dialog("Create New Subject")
def create_subject_dialogue(teacher_id):
    st.write("Enter the Details of New Subjects")
    sub_code=st.text_input("Subject code",placeholder="ME-102")
    sub_name=st.text_input("Subject Name",placeholder="Introduction to Mechanical Engineer")
    sub_section=st.text_input("Section",placeholder="B")
    
    if st.button("Create Now",type="primary",width="stretch"):
        if sub_code and sub_name and sub_section:
            try:
                create_subject(sub_code,sub_name,sub_section,teacher_id)
                st.toast("Subject Created Successfully")
                st.rerun()
            except Exception as e:
                st.error(f"Error:{str(e)}")
                
        else:
            st.warning("Please fill all the Fields")