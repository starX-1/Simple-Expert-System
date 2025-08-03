# Import necessary Flask modules
from flask import Flask, request, jsonify
from flask_cors import CORS # To handle Cross-Origin Resource Sharing

# Initialize the Flask application
app = Flask(__name__)
# Enable CORS for all routes, allowing your React frontend to connect
CORS(app)

# Define the rules for the expert system
# In a real-world scenario, these rules would be much more extensive
# and based on medical guidelines. This is a simplified example.
DIABETES_RULES = {
    "type_1_diabetes": {
        "symptoms": ["frequent_urination", "increased_thirst", "unexplained_weight_loss"],
        "diagnosis": "Possible Type 1 Diabetes. Please consult a medical professional for proper diagnosis and treatment."
    },
    "type_2_diabetes": {
        "symptoms": ["frequent_urination", "increased_thirst", "blurred_vision", "slow_healing_sores"],
        "diagnosis": "Possible Type 2 Diabetes. Please consult a medical professional for proper diagnosis and treatment."
    },
    "general_diabetes_symptoms": {
        "symptoms": ["fatigue", "increased_hunger", "tingling_hands_feet"],
        "diagnosis": "You are experiencing general symptoms that could be related to diabetes. It's highly recommended to consult a medical professional for a thorough check-up."
    }
}

@app.route('/diagnose', methods=['POST'])
def diagnose_diabetes():
    """
    API endpoint to receive symptoms and provide a diabetes diagnosis.
    Expects a JSON payload with a list of active symptoms.
    Example payload: {"symptoms": ["frequent_urination", "increased_thirst"]}
    """
    try:
        # Get the JSON data from the request
        data = request.get_json()
        if not data or 'symptoms' not in data:
            return jsonify({"error": "Invalid input: 'symptoms' list is required."}), 400

        # Extract active symptoms from the request
        active_symptoms = set(data['symptoms'])
        print(f"Received symptoms: {active_symptoms}") # For debugging

        diagnosis_result = "Based on the provided symptoms, diabetes is unlikely. However, if you have health concerns, always consult a medical professional."
        matched_rule = False

        # Iterate through rules to find a match
        # Prioritize more specific diagnoses (Type 1, Type 2)
        if all(symptom in active_symptoms for symptom in DIABETES_RULES["type_1_diabetes"]["symptoms"]):
            diagnosis_result = DIABETES_RULES["type_1_diabetes"]["diagnosis"]
            matched_rule = True
        elif all(symptom in active_symptoms for symptom in DIABETES_RULES["type_2_diabetes"]["symptoms"]):
            diagnosis_result = DIABETES_RULES["type_2_diabetes"]["diagnosis"]
            matched_rule = True
        elif all(symptom in active_symptoms for symptom in DIABETES_RULES["general_diabetes_symptoms"]["symptoms"]):
            diagnosis_result = DIABETES_RULES["general_diabetes_symptoms"]["diagnosis"]
            matched_rule = True

        # Return the diagnosis as a JSON response
        return jsonify({"diagnosis": diagnosis_result})

    except Exception as e:
        # Handle any errors during processing
        print(f"Error during diagnosis: {e}")
        return jsonify({"error": "An internal server error occurred."}), 500

# Run the Flask app
if __name__ == '__main__':
    # This runs the development server.
    # For production, use a production-ready WSGI server like Gunicorn or uWSGI.
    app.run(debug=True, port=5000) # Run on port 5000