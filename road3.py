import mysql.connector
import pandas as pd

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="9164450087",
    database="road"
)
cursor = conn.cursor()

accidents = pd.read_csv("C:/Users/localadmin/Documents/case 1/cleaned_accidents.csv")

cursor.execute("""
CREATE TABLE IF NOT EXISTS accidents (
    Accident_ID INT AUTO_INCREMENT PRIMARY KEY,
    Date_Time DATETIME,
    Location VARCHAR(255),
    Number_of_Vehicles INT,
    Casualties INT,
    Accident_Severity VARCHAR(50)
)
""")

# Insert data row by row
for _, row in accidents.iterrows():
    cursor.execute("""
        INSERT INTO accidents (Date_Time, Location, Number_of_Vehicles, Casualties, Accident_Severity)
        VALUES (%s, %s, %s, %s, %s)
    """, (row['Date_Time'], row['Location'], row['Number_of_Vehicles'], row['Casualties'], row['Accident_Severity']))

conn.commit()
print(" cleaned_accidents.csv loaded into accidents table.")

# --- Load merged_accident_sensor_data.csv ---
merged = pd.read_csv("C:/Users/localadmin/Documents/case 1/cleaned_accident_sensor_data.csv")

cursor.execute("""
CREATE TABLE IF NOT EXISTS merged_accidents_sensors (
    ID INT AUTO_INCREMENT PRIMARY KEY,
    Date_Time DATETIME,
    Location VARCHAR(255),
    Accident_Severity VARCHAR(50),
    Number_of_Vehicles INT,
    Casualties INT,
    Vehicle_Count INT,
    Average_Speed FLOAT,
    Congestion_Code INT,
    hour INT
)
""")

for _, row in merged.iterrows():
    cursor.execute("""
        INSERT INTO merged_accidents_sensors (Date_Time, Location, Accident_Severity,
        Number_of_Vehicles, Casualties, Vehicle_Count, Average_Speed, Congestion_Code, hour)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """, (row['Date_Time'], row['Location'], row['Accident_Severity'],
          row['Number_of_Vehicles'], row['Casualties'], row['Vehicle_Count'],
          row['Average_Speed'], row['Congestion_Code'], row['hour']))

conn.commit()
print(" cleaned_accident_sensor_data.csv loaded into merged_accidents_sensors table.")

# Close connection
cursor.close()
conn.close()
