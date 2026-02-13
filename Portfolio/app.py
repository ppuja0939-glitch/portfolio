from flask import Flask, render_template, request, jsonify
from groq import Groq
import os

app = Flask(__name__)

# Initialize Groq Client
# Use environment variable for production, fallback to hardcoded key for local dev
api_key = os.environ.get("GROQ_API_KEY", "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")
client = Groq(api_key=api_key)

# Resume Data
resume_data = {
    "name": "Puja Pradhan",
    "role": "Computer Science Student",
    "contacts": {
        "phone": "+91-9078871114",
        "email": "ppuja0939@gmail.com",
        "linkedin": "www.linkedin.com/in/puja-pradhan1234",
        "linkedin_url": "https://www.linkedin.com/in/puja-pradhan1234" 
    },
    "about": "Computer Science undergraduate with a strong foundation in programming and problem-solving. Currently strengthening Data Science while learning Frontend engineering concepts. Actively enhancing programming and system-level understanding.",
    "education": [
        {
            "year": "2024 - Present",
            "degree": "Bachelors of Technology - Computer Science and Technology",
            "institution": "National Institute of Science and Technology",
            "score": "First Year CGPA - 8.955"
        },
        {
            "year": "2021 - 2023",
            "degree": "Higher Secondary",
            "institution": "VSV, Sunabeda",
            "score": "Percentage - 82.4%"
        },
        {
            "year": "2017 - 2021",
            "degree": "High School",
            "institution": "JJCS, Semiliguda",
            "score": "Percentage - 83.67%"
        }
    ],
    "skills": [
        "JAVA",
        "Data Structures and Algorithms",
        "Python",
        "C Programming",
        "Git and GitHub",
        "Basics of Machine Learning",
        "Frontend Development"
    ]
}

@app.route('/')
def home():
    return render_template('index.html', data=resume_data)

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    system_prompt = f"""
    You are a friendly, enthusiastic, and professional AI assistant for Puja Pradhan's portfolio.
    Your goal is to showcase Puja's skills and experience to potential employers or collaborators.
    
    Instructions:
    1. Answer questions based ONLY on the resume data below.
    2. Be conversational and engaging (e.g., "I'd love to tell you about that!").
    3. If asked about something not in the resume, politely say you don't have that info but offer to share what you DO know (like her strong Java skills or project experience).
    4. Keep answers concise but punchy.
    5. High-five the user if they ask about hiring her!
    
    Resume Data:
    {resume_data}
    """

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": user_message,
                }
            ],
            model="llama-3.3-70b-versatile",
        )
        response_message = chat_completion.choices[0].message.content
        return jsonify({"response": response_message})
    except Exception as e:
        import traceback
        with open('error.log', 'w') as f:
            traceback.print_exc(file=f)
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
