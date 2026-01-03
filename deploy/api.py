from flask import Flask, request, jsonify
import joblib
import pandas as pd
from datetime import datetime

model = joblib.load('event_date_prediction_model.pkl')

def predict_event_date(input_data):
    loaded_model = joblib.load('event_date_prediction_model.pkl')
    input_df = pd.DataFrame([input_data])
    predicted_components = loaded_model.predict(input_df)
    year, month, day, hour, minute, second = predicted_components[0]
    predicted_date = datetime(int(year), int(month), int(day), int(hour), int(minute), int(second))
    return predicted_date.strftime('%Y-%m-%d %H:%M:%S')


app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        
        input_data = request.form
        event_data = {
            'Event_ID': int(input_data.get("Event_ID")),
            'Event_Type': input_data.get("Event_Type"),
            'Budget (SAR)': int(input_data.get("Budget")),
            'Number_of_Attendees': int(input_data.get("Number_of_Attendees")),
            'Event_Location': input_data.get("Event_Location"),
            'Event_Duration (hours)': float(input_data.get("Event_Duration")),
            'Setup_Time (hours)': float(input_data.get("Setup_Time")),
            'Event_Purpose': input_data.get("Event_Purpose"),
            'Catering_Required': input_data.get("Catering_Required"),
            'Tech_Requirements': input_data.get("Tech_Requirements"),
            'Audience_Type': input_data.get("Audience_Type"),
            'Season': input_data.get("Season"),
            'Previous_Event_Time (hours)': float(input_data.get("Previous_Event_Time")),
            'Venue_Size (sqm)': float(input_data.get("Venue_Size"))
        }
        predicted_date = predict_event_date(event_data)
        return  jsonify({
            'predicted_event_date': predicted_date
        })
    except Exception as e :
        return jsonify({
            'error': str(e)
        }), 400 


if __name__ == '__main__':
    app.run(debug=True)
    
