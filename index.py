from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk 
from faker import Faker
import random

# Generate sample data
fake = Faker()

# Sample project data
projects = {}
for i in range(100):
    project_id = str(i + 1)  # IDs start from 1
    project = {
        "id": project_id,
        "name": fake.company(),
        "description": fake.text(),
        "expected_start_date": fake.date_this_year().isoformat(),
        "expected_end_date": fake.date_this_year().isoformat(),
        "actual_start_date": fake.date_this_year().isoformat(),
        "actual_end_date": fake.date_this_year().isoformat()
    }
    projects[project_id] = project

# Sample location data
locations = {}
for i in range(100):
    project_id = str(i + 1)  # IDs start from 1
    location = {
        "project_code": f"PROJ00{i // 10 + 1}",
        "location_no": f"Location_{i}",
        "location_city": f"City_{i}",
        "location_country": "Country_" + random.choice(["A", "B", "C"]),
        "location_zipcode": random.randint(10000, 99999),
        "no_of_successful_minings": random.randint(0, 1000)
    }
    locations[project_id] = location

# Sample staff data
staff_data = {}
for i in range(100):
    project_id = str(i + 1)  # IDs start from 1
    if project_id not in staff_data:
        staff_data[project_id] = []
    staff_record = {
        "project_code": f"PROJ00{i // 10 + 1}",
        "working_under_manager_id": 101,
        "staff_id": 300 + i,
        "staff_name": f"Staff {i + 1}",
        "staff_email": f"staff{i + 1}@example.com",
        "staff_mobile_number": f"1234567{i + 1000}",
        "staff_experience_years": i % 6,
        "wage_per_hour": 15 + i % 5
    }
    staff_data[project_id].append(staff_record)


# Function to clear the previous table
def clear_table(table):
    table.delete(*table.get_children())

# Function to display project data
def display_project_data():
    project_id = project_id_entry.get()
    clear_table(location_table)  # Clear previous location data
    clear_table(staff_table)     # Clear previous staff data
    project_data = projects.get(project_id)
    if project_data:
        project_table.place(relx=0.05, rely=0.6, anchor=W)
        location_table.place_forget()  # Hide location table
        staff_table.place_forget()     # Hide staff table
        project_table.insert('', 'end', values=(
            project_data.get('id', ''),
            project_data.get('name', ''),
            project_data.get('description', ''),
            project_data.get('expected_start_date', ''),
            project_data.get('expected_end_date', ''),
            project_data.get('actual_start_date', ''),
            project_data.get('actual_end_date', '')
        ))
    project_table.place(relx=0.15, rely=0.6, anchor=W)

# Function to display location data
def display_location_data():
    project_id = project_id_entry.get()
    clear_table(project_table)  # Clear previous project data
    clear_table(staff_table)    # Clear previous staff data
    location_data = locations.get(project_id)
    if location_data:
        location_table.place(relx=0.05, rely=0.6, anchor=W)
        project_table.place_forget()  # Hide project table
        staff_table.place_forget()     # Hide staff table
        location_table.insert('', 'end', values=(
            location_data.get('project_code', ''),
            location_data.get('location_no', ''),
            location_data.get('location_city', ''),
            location_data.get('location_country', ''),
            location_data.get('location_zipcode', ''),
            location_data.get('no_of_successful_minings', '')
        ))
    location_table.place(relx=0.2, rely=0.6, anchor=W)


# Function to display staff data
def display_staff_data():
    project_id = project_id_entry.get()
    clear_table(project_table)  # Clear previous project data
    clear_table(location_table)  # Clear previous location data
    clear_table(staff_table)  # Clear previous staff data
    project_table.place_forget()  # Hide project table
    location_table.place_forget() # Hide location table
    
    staff_records = staff_data.get(project_id)
    if staff_records:
        for staff in staff_records:
            staff_table.insert('', 'end', values=(
                staff.get('project_code', ''),
                staff.get('working_under_manager_id', ''),
                staff.get('staff_id', ''),
                staff.get('staff_name', ''),
                staff.get('staff_email', ''),
                staff.get('staff_mobile_number', ''),
                staff.get('staff_experience_years', ''),
                staff.get('wage_per_hour', '')
            ))
        staff_table.place(relx=0.08, rely=0.6, anchor=W)


# App setup
app = Tk()
app.title("Mining Application")

# Screen size
screen_width = app.winfo_screenwidth()
screen_height = app.winfo_screenheight()

# Window size as 100% for 15 inch Mac screen
window_width = int(screen_width * 0.8)
window_height = int(screen_height * 0.8)
app.geometry(f"{window_width}x{window_height}")

# Custom colors
bg_color1 = "#051615"  # Dark green
bg_color2 = "#18434e"  # Light green
text_color = "#d8ddea"  # Light grey
button_color = "#2f5050"  # Darker greyish-blue
table_color = "#cad2c5"  # Light greenish-grey
input_box_color = "#e8e8e8"  # Light grey


# Load background image
bg_image = Image.open("bg.webp")
bg_photo = ImageTk.PhotoImage(bg_image.resize((app.winfo_screenwidth(), app.winfo_screenheight())))

# Create canvas with background image
canvas = Canvas(app, width=app.winfo_screenwidth(), height=app.winfo_screenheight(), highlightthickness=0)
canvas.create_image(0, 0, anchor=NW, image=bg_photo)
canvas.grid(row=0, column=0, sticky="nsew")
# GUI elements
title = Label(app, text="Mining Application", font=("Parisienne", 36, "bold"), bg=bg_color1, fg=text_color)
title.place(relx=0.5, rely=0.1, anchor=CENTER)

# Label and Entry for project ID
project_id_label = Label(app, text="Enter Project ID:", font=("Comfortaa", 18), bg=bg_color2, fg=text_color)
project_id_label.place(relx=0.3, rely=0.3, anchor=CENTER)

project_id_entry = Entry(app, font=("Comfortaa", 18), bg=input_box_color, fg=bg_color1, bd=2, relief="flat")
project_id_entry.place(relx=0.5, rely=0.3, anchor=CENTER)

# Tables for displaying data
project_table = ttk.Treeview(app, columns=('ID', 'Name', 'Description', 'ExpectedSD', 'ExpectedED', 'ActualSD', 'ActualED'), show='headings')
# Table columns and styling
project_table.heading('ID', text='ID')
project_table.heading('Name', text='Name of Project')
project_table.heading('Description', text='Description')
project_table.heading('ExpectedSD', text='Expected Start Date')
project_table.heading('ExpectedED', text='Expected End Date')
project_table.heading('ActualSD', text='Actual Start Date')
project_table.heading('ActualED', text='Actual End Date')

location_table = ttk.Treeview(app, columns=('Project Code', 'Location No', 'Location City', 'Location Country', 'Location Zipcode', 'No. of Successful Minings'), show='headings')
# Table columns and styling
location_table.heading('Project Code', text='Project Code')
location_table.heading('Location No', text='Location No')
location_table.heading('Location City', text='Location City')
location_table.heading('Location Country', text='Location Country')
location_table.heading('Location Zipcode', text='Location Zipcode')
location_table.heading('No. of Successful Minings', text='No. of Successful Minings')

staff_table = ttk.Treeview(app, columns=('Project Code', 'Manager ID', 'Staff ID', 'Staff Name', 'Staff Email', 'Staff Mobile Number', 'Experience Years', 'Wage per Hour'), show='headings')
# Table columns and styling
staff_table.heading('Project Code', text='Project Code')
staff_table.heading('Manager ID', text='Manager ID')
staff_table.heading('Staff ID', text='Staff ID')
staff_table.heading('Staff Name', text='Staff Name')
staff_table.heading('Staff Email', text='Staff Email')
staff_table.heading('Staff Mobile Number', text='Staff Mobile Number')
staff_table.heading('Experience Years', text='Experience Years')
staff_table.heading('Wage per Hour', text='Wage per Hour')

# Buttons to display data
project_button = Button(app, text="Show Project Data", font=("Comfortaa", 16), command=display_project_data, bg=button_color, fg=bg_color1, bd=0, padx=10, pady=5)
project_button.place(relx=0.3, rely=0.4, anchor=CENTER)

location_button = Button(app, text="Show Location Data", font=("Comfortaa", 16), command=display_location_data, bg=button_color, fg=bg_color1, bd=0, padx=10, pady=5)
location_button.place(relx=0.5, rely=0.4, anchor=CENTER)

staff_button = Button(app, text="Show Staff Data", font=("Comfortaa", 16), command=display_staff_data, bg=button_color, fg=bg_color1, bd=0, padx=10, pady=5)
staff_button.place(relx=0.7, rely=0.4, anchor=CENTER)

# Run app
app.mainloop()
