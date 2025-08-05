import flask
from flask import Flask, request, render_template
import joblib
import pandas as pd
import numpy as np

# Initialize the Flask application
app = Flask(__name__)

# --- Load All The Saved Files ---
model = joblib.load('random_forest_satisfaction_model.joblib')
scaler = joblib.load('scaler.joblib')
column_order = joblib.load('column_order.joblib')

print("✅ Backend is ready: Model, scaler, and column order loaded successfully!")


@app.route('/')
def home():
    """Renders the home page with the input form."""
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    """Receives user input, processes it, and returns a prediction with 3 levels."""
    try:
        # Get all the data from the form as a dictionary
        form_data = request.form.to_dict()

        # --- PREPARE THE INPUT DATA ---
        # Create a copy for our business rule logic before converting to float
        raw_values = form_data.copy()

        # Convert numeric fields from string to float
        for key, value in form_data.items():
            if key not in ['Gender', 'Customer Type', 'Type of Travel', 'Class']:
                form_data[key] = float(value)
        
        input_df_raw = pd.DataFrame([form_data])
        input_df_processed = pd.get_dummies(input_df_raw, columns=['Gender', 'Customer Type', 'Type of Travel', 'Class'], drop_first=True)
        input_df_aligned = input_df_processed.reindex(columns=column_order, fill_value=0)

        # --- MAKE THE PREDICTION ---
        scaled_features = scaler.transform(input_df_aligned)
        prediction = model.predict(scaled_features)
        prediction_proba = model.predict_proba(scaled_features)

        # --- APPLY BUSINESS RULE FOR 3-LEVEL OUTPUT ---
        final_output_text = ""
        confidence_score = 0

        if prediction[0] == 1:
            # If the model predicts satisfied, we keep it.
            final_output_text = "Satisfied"
            confidence_score = prediction_proba[0][1]
        else:
            # If model predicts 'neutral or dissatisfied', we apply our rule.
            # Get the key values from the original form data
            arrival_delay = float(raw_values.get('Arrival Delay in Minutes', 0))
            seat_comfort = float(raw_values.get('Seat comfort', 0))
            cleanliness = float(raw_values.get('Cleanliness', 0))
            food_and_drink = float(raw_values.get('Food and drink', 0))

            # Calculate the average of key service ratings
            avg_key_rating = (seat_comfort + cleanliness + food_and_drink) / 3

            # Apply the rule
            if arrival_delay > 30 or avg_key_rating <= 2.0:
                final_output_text = "Dissatisfied"
            else:
                final_output_text = "Neutral"
            
            # The confidence is in the original 'neutral or dissatisfied' prediction
            confidence_score = prediction_proba[0][0]
        
        # Format the final result string
        result = f"{final_output_text} (Confidence: {confidence_score:.2%})"

        # Render the page again, but this time with the new prediction result
        return render_template('index.html', prediction_text=result, raw_form_data=raw_values)

    except Exception as e:
        return render_template('index.html', prediction_text=f"Error processing request: {e}")


if __name__ == "__main__":
    app.run(debug=True)
