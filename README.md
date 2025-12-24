# AI-Powered PPT Generator 📊

An AI-driven web application that generates clean, professional PowerPoint presentations automatically based on user input.  
Built using Streamlit, python-pptx, and n8n, this tool converts natural language prompts into structured PPT slides in seconds.

---

## Features

- Generate PowerPoint presentations using natural language prompts  
- Choose presentation style and target audience  
- Automatically structured slides with titles and bullet points  
- Clean white background with black text (professional standard)  
- Download ready-to-use `.pptx` files instantly  
- Interactive UI built with Streamlit  
- Backend automation using n8n workflows  

---

## Tech Stack

- Python  
- Streamlit  
- python-pptx  
- n8n  
- REST APIs  

---
## Project Structure
pptgen/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md

---

## Installation & Setup

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
python -m venv venv
Activate virtual environment

Windows

venv\Scripts\activate


Mac/Linux

source venv/bin/activate

Install dependencies
pip install -r requirements.txt

Run the app
streamlit run app.py
How It Works

User enters topic, number of slides, tone, and audience

Streamlit sends data to an n8n webhook

AI generates slide content (titles and bullet points)

python-pptx converts AI output into a PowerPoint file

User downloads the presentation instantly

Example Prompt
Create a clean and professional presentation on Machine Learning with real-world examples.

Use Cases

Students

Professionals

Educators

AI automation demos

Portfolio and LinkedIn projects

Notes

Generated PPT files are ignored using .gitignore

Virtual environment files are excluded

No sensitive data is stored in the repository

Author

Karthaveerya Ragula
Aspiring Data Scientist & AI Engineer

If you like this project, feel free to star the repository ⭐


