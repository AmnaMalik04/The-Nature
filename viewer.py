import tkinter as tk
from tkinter import ttk
import mysql.connector

class DatabaseViewer(tk.Frame):
    def __init__(self, root=None):
        super().__init__(root)
        self.root = root
        self.root.title("Weather Database Viewer")
        self.root.geometry("800x600")

        # Create a menu bar
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        # Create a File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Exit", command=root.quit)
        menubar.add_cascade(label="File", menu=file_menu)

        # Add labels for current weather and whole week forecast
        self.label_current_weather = tk.Label(self.root, text="Current Weather", font=("Helvetica", 14, "bold"))
        self.label_current_weather.pack(pady=10)

        # Create a Treeview widget for current weather
        self.tree_current_weather = ttk.Treeview(self.root, columns=("City", "Temperature", "Humidity", "Pressure", "Wind Speed", "Description"), show="headings")
        self.tree_current_weather.heading("City", text="City")
        self.tree_current_weather.heading("Temperature", text="Temperature")
        self.tree_current_weather.heading("Humidity", text="Humidity")
        self.tree_current_weather.heading("Pressure", text="Pressure")
        self.tree_current_weather.heading("Wind Speed", text="Wind Speed")
        self.tree_current_weather.heading("Description", text="Description")
        self.tree_current_weather.pack(fill="both", expand=True)

        # Add a label for whole week forecast
        self.label_whole_week_forecast = tk.Label(self.root, text="Whole Week Forecast", font=("Helvetica", 14, "bold"))
        self.label_whole_week_forecast.pack(pady=10)

        # Create a Treeview widget for whole week forecast
        self.tree_whole_week_forecast = ttk.Treeview(self.root, columns=("City", "Day Temperature", "Night Temperature", "Humidity", "Pressure", "Wind Speed", "Description"), show="headings")
        self.tree_whole_week_forecast.heading("City", text="City")
        self.tree_whole_week_forecast.heading("Day Temperature", text="Day Temperature")
        self.tree_whole_week_forecast.heading("Night Temperature", text="Night Temperature")
        self.tree_whole_week_forecast.heading("Humidity", text="Humidity")
        self.tree_whole_week_forecast.heading("Pressure", text="Pressure")
        self.tree_whole_week_forecast.heading("Wind Speed", text="Wind Speed")
        self.tree_whole_week_forecast.heading("Description", text="Description")
        self.tree_whole_week_forecast.pack(fill="both", expand=True)

        # Adjust column widths
        self.adjust_column_widths()

        # Load data from the database
        self.load_data()

    def load_data(self):
        # Connect to the MySQL database
        conn = mysql.connector.connect(
            host='localhost', username='root', password='230201074@ist',
            database='weather_db'
        )
        cursor = conn.cursor()

        # Fetch data for current weather
        cursor.execute("SELECT city,temp,humidity,pressure,wind_speed,description FROM weather_db")
        rows = cursor.fetchall()

        # Insert data into the Treeview for current weather
        for row in rows:
            self.tree_current_weather.insert("", "end", values=row)

        # Fetch data for whole week forecast
        cursor.execute("SELECT city,temp_day,temp_night,humidity,pressure,wind_speed,description,icon,date_time FROM weather_days")
        rows = cursor.fetchall()

        # Insert data into the Treeview for whole week forecast
        for row in rows:
            self.tree_whole_week_forecast.insert("", "end", values=row)

        # Close the connection
        conn.close()

    def adjust_column_widths(self):
        # Adjust column widths for current weather Treeview
        for col in self.tree_current_weather["columns"]:
            self.tree_current_weather.column(col, width=100)

        # Adjust column widths for whole week forecast Treeview
        for col in self.tree_whole_week_forecast["columns"]:
            self.tree_whole_week_forecast.column(col, width=100)

if __name__ == "__main__":
    root = tk.Tk()
    app = DatabaseViewer(root)
    app.pack(fill="both", expand=True)

    # Configure styles
    style = ttk.Style()
    style.theme_use("default")
    style.configure("Treeview", background="white", foreground="black", fieldbackground="white")

    root.mainloop()
