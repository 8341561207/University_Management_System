# University Management System
# link:

https://universitymanagementsystem-by-reyyikusum.streamlit.app/

A simple University Management System built using Streamlit and Python.

## Features

* Create Colleges
* Add Students
* Add Teachers
* Display Students
* Display Teachers
* List All Colleges

## Technologies Used

* Python
* Streamlit

## Installation

Install Streamlit using pip:

```bash
pip install streamlit
```

## Run the Project

Save the file as `app.py`

Run the project using:

```bash
streamlit run app.py
```

## Project Structure

### Classes Used

#### college

Stores:

* College name
* Students list
* Teachers list

Methods:

* `add_student()`
* `add_teacher()`

#### person

Base class containing:

* Name
* Branch

#### student

Inherits from `person`

Stores:

* Roll Number
* Name
* Branch

#### teacher

Inherits from `person`

Stores:

* Name
* Branch
* Subject

## Functionalities

### Create College

Creates a new college and stores it in session state.

### Add Student

Adds a student to the selected college.

### Add Teacher

Adds a teacher to the selected college.

### Display Students

Displays all students available in a selected college.

### Display Teachers

Displays all teachers available in a selected college.

### List Colleges

Displays all created colleges.

## Session State

`st.session_state` is used to store colleges during runtime.

## Example

1. Create College
2. Add Students
3. Add Teachers
4. Display Records

## Author
Reyyi Kusum

Developed using Python and Streamlit.
