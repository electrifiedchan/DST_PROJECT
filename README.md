Airline Passenger Satisfaction Prediction
(This is a placeholder image. You can replace this link with a screenshot of your own running application!)

📋 Project Overview
This project is an end-to-end machine learning application designed to predict airline passenger satisfaction. It involves training a RandomForestClassifier model on a comprehensive dataset of passenger details and flight experiences. The trained model is then deployed locally using a Flask web application, providing an interactive user interface where users can input passenger data and receive a real-time satisfaction prediction.

The primary goal is to identify the key drivers of passenger satisfaction and provide a tool that can help airlines understand and improve their services. The web app classifies passengers into one of three categories: Satisfied, Neutral, or Dissatisfied.

✨ Features
Interactive Web Interface: A user-friendly web form for inputting passenger and flight details.

Real-Time Predictions: The deployed model provides instant satisfaction predictions with a confidence score.

Star Rating System: An intuitive star-based system for rating various service aspects, enhancing user experience.

3-Level Classification: The output is categorized into "Satisfied," "Neutral," or "Dissatisfied" using a combination of machine learning and business logic for more actionable insights.

Clean & Responsive UI: The frontend is built with Tailwind CSS for a modern look that works on both desktop and mobile devices.

🛠️ Tech Stack
Backend: Python, Flask

Machine Learning: Scikit-learn, Pandas, NumPy

Model Serialization: Joblib

Frontend: HTML, Tailwind CSS, JavaScript

Development Environment: VS Code, Jupyter Notebook

📂 Project Structure
The project is organized into a standard Flask application structure:

/DST_PROJECT/
|
|-- app.py                     # The Flask backend server
|-- train_model.py             # (Optional) The script used to train the model
|-- random_forest_satisfaction_model.joblib  # The saved, trained model
|-- scaler.joblib              # The saved feature scaler
|-- column_order.joblib        # The saved list of column names
|-- airline_full_data.csv      # The dataset used for training
|-- README.md                  # This file
|
|-- /templates/
    |
    |-- index.html             # The HTML frontend for the web page

🚀 Setup and Installation
To run this project on your local machine, follow these steps:

1. Clone the Repository (or setup the folder)

Make sure you have all the files from this project in a single folder.

2. Create a Virtual Environment (Recommended)

It's good practice to create a virtual environment to keep dependencies isolated.

# Navigate to your project folder
cd C:\DST_PROJECT

# Create a virtual environment
python -m venv venv

# Activate the virtual environment
venv\Scripts\activate

3. Install Dependencies

Install all the required Python libraries using pip.

pip install flask pandas scikit-learn joblib

4. Run the Web Application

Execute the app.py script to start the Flask server.

python app.py

5. Access the Application

Open your web browser and navigate to the following address:

http://127.0.0.1:5000

You should now see the web application running and can start making predictions!

⚙️ How It Works
The application workflow is divided into two main parts:

Offline Training:

The dataset is loaded, cleaned, and preprocessed (handling missing values, one-hot encoding categorical features).

The data is split into training and testing sets.

Features are scaled using StandardScaler.

A RandomForestClassifier model is trained on the data.

The final trained model, scaler, and column order are serialized and saved as .joblib files.

Online Prediction (Flask App):

The Flask server starts and loads the three .joblib files into memory.

The user fills out the form on the index.html page and clicks "Predict."

The form data is sent to the /predict route in app.py.

The backend script preprocesses the user's input in the exact same way as the training data.

The processed data is fed to the loaded model, which returns a prediction and a probability score.

A business logic layer further refines the "unhappy" category into "Neutral" or "Dissatisfied."

The final result is sent back to the index.html page and displayed to the user.

🔮 Future Improvements
Cloud Deployment: Deploy the Flask application to a cloud service like Heroku, AWS, or Google Cloud Platform to make it publicly accessible.

Advanced Model: Experiment with more advanced models like XGBoost or LightGBM to potentially improve prediction accuracy.

Data Visualization: Add a dashboard page that shows visualizations of the training data and feature importances.

Database Integration: Store user prediction history in a database like SQLite or PostgreSQL.
