import streamlit as st
from src.database.config import supabase
from src.database.db import enroll_student_to_subject
import time
from PIL import Image

@st.dialog("Capture or Upload photos")
def add_photos_dialogue():
    st.write("Add Classroom Photos to take Attenndance")
    
    if 'photo_tab' not in st.session_state:
        st.session_state.photo_tab="camera"
        
    t1,t2=st.columns(2)
    with t1:
        type_camera='primary' if st.session_state.photo_tab=='camera' else 'tertiary'
        if st.button("Camera",type=type_camera,width='stretch'):
            st.session_state.photo_tab='camera'
            
    with t2:
        type_upload='primary' if st.session_state.photo_tab=='upload' else 'tertiary'
        if st.button("Upload Photos",type=type_camera,width='stretch'):
            st.session_state.photo_tab='upload'
            
    if st.session_state.photo_tab=='camera':
        img=st.camera_input("Capture",key='dialogue_cam')
        if img:
            st.session_state.attendance_images.append(Image.open(img))
            st.toast("Photos captured successfully")
            st.rerun()
            
    if st.session_state.photo_tab=='upload':
        uploaded_files=st.file_uploader("Upload Images",type=['jpg','png','jpeg'],accept_multiple_files=True,key='dialogue_upload')
        if uploaded_files:
            for f in uploaded_files:
                st.session_state.attendance_images.append(Image.open(f))
            st.toast("Photos uploaded successfully")
            st.rerun()
    st.divider()
    if st.button('Done',type='primary',width='stretch'):
        st.rerun()