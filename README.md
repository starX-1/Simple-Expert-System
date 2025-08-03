# Diabetes Diagnosis Expert System

This is a simple rule-based expert system built with Flask to provide preliminary diabetes diagnosis based on user-reported symptoms. It is intended for educational purposes only and should not be used as a substitute for professional medical advice.

## Features
- **REST API**: Accepts a JSON payload with a list of symptoms and returns a possible diabetes diagnosis.
- **Rule-based Logic**: Uses predefined rules to match symptoms with potential Type 1, Type 2, or general diabetes-related diagnoses.
- **CORS Support**: Enables integration with frontends (e.g., React) by allowing cross-origin requests.

## Prerequisites
- Python 3.6+
- Flask (`pip install flask`)
- Flask-CORS (`pip install flask-cors`)

## Installation
1. Clone or download the project.
2. Install dependencies:
   ```bash
   pip install flask flask-cors
   ```
3. Run the application:
   ```bash
   python app.py
   ```

## Usage
- The API runs on `http://localhost:5000` by default.
- Send a POST request to `/diagnose` with a JSON payload containing a list of symptoms. Example:
  ```json
  {
    "symptoms": ["frequent_urination", "increased_thirst", "unexplained_weight_loss"]
  }
  ```
- The API responds with a JSON object containing a diagnosis message, e.g.:
  ```json
  {
    "diagnosis": "Possible Type 1 Diabetes. Please consult a medical professional for proper diagnosis and treatment."
  }
  ```

## Code Structure
- **app.py**: Main Flask application with:
  - Rule definitions for diabetes symptoms and diagnoses.
  - `/diagnose` endpoint to process symptoms and return a diagnosis.
  - Error handling for invalid inputs or server issues.
  - Development server setup (port 5000).

## Line-by-Line Code Explanation
Below is a detailed explanation of each line in `app.py`:

```python
# Import necessary Flask modules
from flask import Flask, request, jsonify
```
- Imports the core Flask components: `Flask` for creating the web app, `request` for handling HTTP requests, and `jsonify` for returning JSON responses.

```python
from flask_cors import CORS
```
- Imports the `CORS` module to enable Cross-Origin Resource Sharing, allowing frontend apps (e.g., React) to communicate with the API.

```python
app = Flask(__name__)
```
- Initializes a new Flask application instance. `__name__` is a Python built-in variable representing the module name.

```python
CORS(app)
```
- Enables CORS for all routes in the Flask app, allowing cross-origin requests from any domain.

```python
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
```
- Defines a dictionary `DIABETES_RULES` containing rules for the expert system. Each rule maps a condition (e.g., `type_1_diabetes`) to a list of required symptoms and a corresponding diagnosis message. This is a simplified example for demonstration.

```python
@app.route('/diagnose', methods=['POST'])
def diagnose_diabetes():
```
- Defines a Flask route for the `/diagnose` endpoint that accepts POST requests. The `diagnose_diabetes` function handles the logic for processing symptoms.

```python
    """
    API endpoint to receive symptoms and provide a diabetes diagnosis.
    Expects a JSON payload with a list of active symptoms.
    Example payload: {"symptoms": ["frequent_urination", "increased_thirst"]}
    """
```
- Docstring explaining the purpose of the endpoint, expected input, and example payload.

```python
    try:
```
- Starts a try-except block to handle potential errors during request processing.

```python
        data = request.get_json()
```
- Retrieves the JSON payload from the incoming POST request.

```python
        if not data or 'symptoms' not in data:
            return jsonify({"error": "Invalid input: 'symptoms' list is required."}), 400
```
- Checks if the payload is missing or lacks a `symptoms` key. If so, returns a JSON error response with a 400 (Bad Request) status code.

```python
        active_symptoms = set(data['symptoms'])
```
- Converts the list of symptoms from the payload into a Python `set` for efficient comparison.

```python
        print(f"Received symptoms: {active_symptoms}")
```
- Prints the received symptoms to the console for debugging purposes.

```python
        diagnosis_result = "Based on the provided symptoms, diabetes is unlikely. However, if you have health concerns, always consult a medical professional."
```
- Sets a default diagnosis message, used if no rules match the provided symptoms.

```python
        matched_rule = False
```
- Initializes a flag to track whether any rule matches the symptoms.

```python
        if all(symptom in active_symptoms for symptom in DIABETES_RULES["type_1_diabetes"]["symptoms"]):
            diagnosis_result = DIABETES_RULES["type_1_diabetes"]["diagnosis"]
            matched_rule = True
```
- Checks if all symptoms required for Type 1 diabetes are present in `active_symptoms`. If true, sets the diagnosis to the Type 1 diabetes message and marks the rule as matched.

```python
        elif all(symptom in active_symptoms for symptom in DIABETES_RULES["type_2_diabetes"]["symptoms"]):
            diagnosis_result = DIABETES_RULES["type_2_diabetes"]["diagnosis"]
            matched_rule = True
```
- If Type 1 rules don’t match, checks for Type 2 diabetes symptoms. If all are present, sets the diagnosis to the Type 2 diabetes message and marks the rule as matched.

```python
        elif all(symptom in active_symptoms for symptom in DIABETES_RULES["general_diabetes_symptoms"]["symptoms"]):
            diagnosis_result = DIABETES_RULES["general_diabetes_symptoms"]["diagnosis"]
            matched_rule = True
```
- If neither Type 1 nor Type 2 rules match, checks for general diabetes symptoms. If all are present, sets the diagnosis to the general symptoms message and marks the rule as matched.

```python
        return jsonify({"diagnosis": diagnosis_result})
```
- Returns the diagnosis as a JSON response with the key `diagnosis`.

```python
    except Exception as e:
```
- Catches any errors that occur during processing.

```python
        print(f"Error during diagnosis: {e}")
```
- Prints the error to the console for debugging.

```python
        return jsonify({"error": "An internal server error occurred."}), 500
```
- Returns a JSON error response with a 500 (Internal Server Error) status code.

```python
if __name__ == '__main__':
```
- Checks if the script is run directly (not imported as a module).

```python
    app.run(debug=True, port=5000)
```
- Starts the Flask development server on port 5000 with debug mode enabled. Debug mode provides detailed error messages and auto-reloads on code changes.

## Rules
The system uses a simplified set of rules for:
- **Type 1 Diabetes**: Matches symptoms like frequent urination, increased thirst, and unexplained weight loss.
- **Type 2 Diabetes**: Matches symptoms like frequent urination, increased thirst, blurred vision, and slow-healing sores.
- **General Diabetes Symptoms**: Matches symptoms like fatigue, increased hunger, and tingling hands/feet.
If no rules match, a default message advises consulting a medical professional.

## Notes
- This is a simplified example. Real-world medical expert systems require extensive, validated rules and data.
- For production, use a WSGI server (e.g., Gunicorn or uWSGI) instead of the Flask development server.
- Always consult a healthcare professional for accurate medical diagnoses.