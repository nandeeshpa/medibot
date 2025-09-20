from flask import Flask, render_template, jsonify, request
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

app = Flask(__name__)

load_dotenv()

GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')
os.environ["GEMINI_API_KEY"] = GEMINI_API_KEY

# Initialize the LLM
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=GEMINI_API_KEY)

# Simple medical prompt
medical_prompt = """You are MediBot, a professional AI medical assistant. 
Provide helpful, accurate medical information while always reminding users to consult healthcare professionals for proper diagnosis and treatment.
Always include appropriate medical disclaimers.

User question: {question}

Please provide a helpful response:"""

@app.route("/")
def index():
    return render_template('chat.html')

@app.route("/get", methods=["GET", "POST"])
def chat():
    msg = request.form["msg"]
    print(f"User question: {msg}")
    
    try:
        # Create the prompt with the user's question
        prompt = medical_prompt.format(question=msg)
        
        # Get response from Gemini
        response = llm.invoke(prompt)
        
        # Extract the content from the response
        answer = response.content if hasattr(response, 'content') else str(response)
        
        print(f"Response: {answer}")
        return str(answer)
        
    except Exception as e:
        print(f"Error: {e}")
        return "I apologize, but I'm experiencing technical difficulties. Please try again later or consult a healthcare professional for medical advice."

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8080, debug=True)