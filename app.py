import streamlit as st
import pandas as pd
import datetime
import database as db

st.set_page_config(page_title="Employee Performance Tracker", layout="centered")
db.create_tables()

st.title("📊 Employee Performance Tracker")

menu = st.sidebar.selectbox("Choose Option", 
    ["Add Employee", "Assign Task", "Update Task Status", "Generate Report", "View Reports"])

if menu == "Add Employee":
    st.header("➕ Add New Employee")
    name = st.text_input("Name")
    dept = st.text_input("Department")
    join_date = st.date_input("Joining Date", datetime.date.today())

    if st.button("Add"):
        db.add_employee(name, dept, str(join_date))
        st.success("Employee added successfully!")

elif menu == "Assign Task":
    st.header("📝 Assign Task to Employee")
    employees = db.get_employees()
    emp_dict = {f"{e[1]} (ID: {e[0]})": e[0] for e in employees}

    emp_selection = st.selectbox("Select Employee", list(emp_dict.keys()))
    task_name = st.text_input("Task Name")
    deadline = st.date_input("Deadline")

    if st.button("Assign Task"):
        db.assign_task(emp_dict[emp_selection], task_name, str(deadline))
        st.success("Task assigned successfully!")

elif menu == "Update Task Status":
    st.header("✅ Update Task Status")
    tasks = db.get_tasks()
    for task in tasks:
        st.write(f"Task: {task[2]} | Deadline: {task[3]} | Status: {task[4]}")
        new_status = st.selectbox(f"Update Status for Task ID {task[0]}", 
                                  ["Pending", "In Progress", "Completed"], key=task[0])
        if st.button("Update", key=f"btn_{task[0]}"):
            db.update_task_status(task[0], new_status)
            st.success("Status updated!")

elif menu == "Generate Report":
    st.header("📅 Generate Monthly Report")
    employees = db.get_employees()
    emp_dict = {f"{e[1]} (ID: {e[0]})": e[0] for e in employees}

    emp_selection = st.selectbox("Select Employee", list(emp_dict.keys()))
    month = st.text_input("Enter Month (YYYY-MM)", value=datetime.datetime.now().strftime("%Y-%m"))

    if st.button("Generate"):
        db.generate_report(emp_dict[emp_selection], month)
        st.success("Report generated!")

elif menu == "View Reports":
    st.header("📈 View All Reports")
    reports = db.get_reports()
    df = pd.DataFrame(reports, columns=["Report ID", "Emp ID", "Month", "Completed", "Pending", "Score"])
    st.dataframe(df)
