import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

merged = pd.read_csv("C:/Users/localadmin/Documents/case 1/cleaned_accident_sensor_data.csv")

merged['Severe_Binary'] = merged['Accident_Severity'].isin(['Severe','Fatal']).astype(int)

X = merged[['hour','Number_of_Vehicles','Casualties','Vehicle_Count','Average_Speed','Congestion_Code']].fillna(0)
y = merged['Severe_Binary']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, shuffle=False)

model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))
