import google.generativeai as genai

genai.configure(api_key="AQ.Ab8RN6LI5a--WrqTra602KOm6LVqbQlHg5SKOzdLhTIbtTwjwg")

model = genai.GenerativeModel("models/gemini-3.6-flash")

def generate_medical_report(disease, confidence):
    try:
        prompt = f"""
        A chest X-ray was analyzed.

        Prediction: {disease}
        Confidence: {confidence:.2f}%

        Write a professional medical report including:
        - Diagnosis
        - Findings
        - Possible causes
        - Recommendations
        - Disclaimer that AI is not a substitute for a doctor.
        """

        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"Unable to generate report: {e}"