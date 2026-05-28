# university management system using streamlit
# pip install streamlit

import streamlit as st
st.set_page_config(
    page_title="University_System",
    layout="wide"
)
st.title("University Management System")
# create a session variable for list of colleges
if "colleges" not in st.session_state:
    st.session_state.colleges=[]
# side bar
menu_choice=st.sidebar.radio(
    "Select Action",
    (
    "Create College",
    "Add Student",
    "Add Teacher",
    "Display Students",
    "Display Teachers",
    "List Colleges")
) 

class college:
    def __init__(self,cname):
        self.cname=cname
        self.students=[]# list of student objects
        self.teachers=[]# list of teachers objects
    def add_student(self,s):
        self.students.append(s)
    def add_teacher(self,t):
        self.teachers.append(t)
    # def display_students(self):
    #     for s in self.students:
    #         st.write(f"{s.name}\n{s.rollno}\n{s.branch}")  
    # def display_teachers(self):
    #     for t in self.teachers:
    #         st.write(f"{t.name}\n{t.rollno}\n{t.branch}")             
class person:
    def __init__(self,branch,name):
        self.branch=branch
        self.name=name
class student(person):
    def __init__(self,rollno,name,branch):
        super().__init__(branch,name)
        self.rollno=rollno

class teacher(person):
    def __init__(self,branch,name,subject):
        super().__init__(branch,name) 
        self.subject=subject 
# finding college out of all available colleges        
def find_college(cname):
    return next((c for c in st.session_state.colleges if c.cname==cname),None)              
# create a new college
if menu_choice=="Create College":
    cname=st.text_input("Enter the College Name: ")
    if st.button("Create"):
        st.session_state.colleges.append(college(cname))
        st.success(f"{cname} created successfully")

# add student
elif menu_choice=="Add Student":
    if not  st.session_state.colleges:
        st.info("Please insert a college first")
    else:
        clgname=st.selectbox("Choose College",[c.cname for c in st.session_state.colleges ])
        roll=st.text_input("Please enter you roll number: ")
        sname=st.text_input("Please enter student name: ")
        branch=st.text_input("Please enter brach name: ")
        if st.button("Add Student"):
            if not(roll and sname and branch and clgname):
                st.error("Please enter all the required information")
            else:
                clg=find_college(clgname)
                clg.add_student(student(roll,sname,branch))  
                st.success("Student added successfully")  
# add teacher
elif menu_choice=="Add Teacher":
    if not st.session_state.colleges:
        st.info("Please insert a college first")
    else:
        clgname=st.selectbox("Choose College",[c.cname for c in st.session_state.colleges ])
        name=st.text_input("Please enter teacher name")
        branch=st.text_input("Please enter branch")
        subject=st.text_input("Please enter subject")
        if st.button("Add Teacher"):
            if not(clgname and name and branch and subject):
                st.error("Please enter all the required information")
            else:
                find_college(clgname).add_teacher(teacher(branch,name,subject))
                st.success("Teacher added successfully") 

# display student
elif menu_choice=="Display Students":
    if not st.session_state.colleges:
        st.info("Please insert a college first")
    else:
        clgname=st.selectbox("Choose College",[c.cname for c in st.session_state.colleges])  
        clg=find_college(clgname)
        st.subheader(f"Students in {clgname}")
        if clg.students:
            for i,s in enumerate(clg.students,1):
                st.write(f"{i}.{s.name}")
        else:
            st.warning("NO Student found")  

# display teacher
elif menu_choice=="Display Teachers":
    if not st.session_state.colleges:
        st.info("Please insert a college first")
    else:
        clgname=st.selectbox("Choose College",[c.cname for c in st.session_state.colleges])  
        clg=find_college(clgname)
        st.subheader(f"Teachers in {clgname}")
        if clg.teachers:
            for i,t in enumerate(clg.teachers,1):
                st.write(f"{i}.{t.name}")
        else:
            st.warning("NO Teacher found")  
elif menu_choice=="List Colleges":
    st.subheader("List of Colleges")
    if not st.session_state.colleges:
        st.info("Please insert a college first")
    else:
        for i,c in enumerate(st.session_state.colleges,1):
            st.write(f"{i}.{c.cname}")






    






