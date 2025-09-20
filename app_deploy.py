import os
from flask import Flask, render_template, request
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Get API key from environment
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')

# Initialize the LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash", 
    google_api_key=GEMINI_API_KEY,
    temperature=0.3
)

# Medical prompt template
medical_prompt = """You are MediBot, a professional AI medical assistant. 
Provide helpful, accurate medical information while always reminding users to consult healthcare professionals for proper diagnosis and treatment.

IMPORTANT DISCLAIMER: This information is for educational purposes only and should not replace professional medical advice.

User question: {question}

Please provide a helpful response with appropriate medical disclaimers:"""

@app.route("/")
def index():
    return render_template('chat.html')

@app.route("/get", methods=["POST"])
def chat():
    try:
        msg = request.form.get("msg", "").strip()
        if not msg:
            return "Please ask a medical question."
        
        # Create the prompt
        prompt = medical_prompt.format(question=msg)
        
        # Get response from Gemini
        response = llm.invoke(prompt)
        answer = response.content if hasattr(response, 'content') else str(response)
        
        return str(answer)
        
    except Exception as e:
        print(f"Error: {e}")
        return "I apologize, but I'm experiencing technical difficulties. Please consult a healthcare professional for medical advice."

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host="0.0.0.0", port=port, debug=False)