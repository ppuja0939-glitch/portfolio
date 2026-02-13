# Portfolio Website with AI Chatbot

A minimalist, responsive portfolio website built with Flask, HTML, and CSS. Features a vibrant dashboard layout and an integrated AI chatbot (powered by Groq) to answer questions based on resume data.

## Features

- **Responsive Dashboard:** Clean, grid-based layout that adapts to mobile and desktop screens.
- **Vibrant UI:** Modern design with gradients, glassmorphism, and hover effects.
- **AI Chatbot Integration:**
  - Powered by Groq API (`llama-3.3-70b-versatile`).
  - Context-aware answers based on your resume.
  - "Quick Question" chips for easy interaction.
- **Dynamic Content:** Resume data (Education, Skills, Contacts) injected via Flask.

## Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML5, CSS3 (Custom Grid/Flexbox), JavaScript (Vanilla)
- **AI:** Groq SDK (LLM integration)

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/yourusername/portfolio.git
    cd portfolio
    ```

2.  **Create a virtual environment (optional but recommended):**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install flask groq
    ```

4.  **Set up API Key:**
    - Open `app.py`.
    - Replace the placeholder API key with your own [Groq API Key](https://console.groq.com/).
    - *Note: For production, store this in an environment variable.*

## Usage

1.  **Run the application:**
    ```bash
    python app.py
    ```

2.  **Open in Browser:**
    Go to `http://127.0.0.1:5000`

## Project Structure

```
portfolio/
├── static/
│   ├── style.css       # Main stylesheet
│   └── chat.js         # Chatbot logic
├── templates/
│   └── index.html      # Main dashboard template
├── app.py              # Flask application & Resume Data
└── README.md           # Project documentation
```

## Customization

- **Resume Data:** Update the `resume_data` dictionary in `app.py` with your own details.
- **Theme:** Modify the CSS variables in `static/style.css` to change the color scheme.

## Deploy to Render

1.  **Push to GitHub:** Ensure your code is in a GitHub repository.
2.  **Create Web Service:**
    - Go to [Render Dashboard](https://dashboard.render.com/).
    - Click **New +** -> **Web Service**.
    - Connect your GitHub repository.
3.  **Configure Settings:**
    - **Runtime:** Python 3
    - **Build Command:** `pip install -r requirements.txt`
    - **Start Command:** `gunicorn app:app`
4.  **Environment Variables:**
    - Scroll down to "Environment Variables".
    - Add Key: `GROQ_API_KEY`
    - Add Value: Your actual Groq API Key.
5.  **Deploy:** Click **Create Web Service**. Render will build and deploy your portfolio!
