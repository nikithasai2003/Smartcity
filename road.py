import pandas as pd

accidents = pd.read_csv("traffic_accident_data.csv")
sensors = pd.read_csv("road_traffic_sensor_data.csv")
print(accidents.shape, sensors.shape)
print(accidents.dtypes)
print(sensors.dtypes)
print(accidents.isna().sum())
print(sensors.isna().sum())
accidents['Date_Time'] = pd.to_datetime(accidents['Date_Time'], errors='coerce')
sensors['Date_Time'] = pd.to_datetime(sensors['Date_Time'], errors='coerce')
from datetime import datetime
today = pd.Timestamp("2025-09-18")
accidents = accidents[accidents['Date_Time'] <= today]
sensors = sensors[sensors['Date_Time'] <= today]
# Fill text with "<missing>"
accidents = accidents.fillna({"Location":"<missing>", "Weather_Condition":"<missing>", "Road_Condition":"<missing>"})
sensors = sensors.fillna({"Location":"<missing>", "Congestion_Level":"<missing>"})

# Fill numeric with median
for col in ['Number_of_Vehicles','Casualties']:
    accidents[col] = accidents[col].fillna(accidents[col].median())

for col in ['Vehicle_Count','Average_Speed']:
    sensors[col] = sensors[col].fillna(sensors[col].median())
accidents = accidents.drop_duplicates()
sensors = sensors.drop_duplicates()
accidents['hour'] = accidents['Date_Time'].dt.hour
accidents['weekday'] = accidents['Date_Time'].dt.day_name()
print(accidents['Accident_Severity'].value_counts())
print(accidents['Location'].value_counts().head(10))
print(accidents.groupby('Weather_Condition')['Accident_ID'].count())
print(accidents['hour'].value_counts().sort_index())
# ----------------------------
# Step 5: Merge Datasets
# ----------------------------
sensors['record_hour'] = sensors['Date_Time'].dt.floor('h')
accidents['acc_hour'] = accidents['Date_Time'].dt.floor('h')

merged = pd.merge_asof(
    accidents.sort_values('acc_hour'),
    sensors.sort_values('record_hour'),
    left_on='acc_hour',
    right_on='record_hour',
    by='Location',
    direction='nearest',
    tolerance=pd.Timedelta("1h")  # lowercase 'h'
)

