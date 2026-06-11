# 🚀 Elevate - AI Resume Reviewer & Interview Coach

Elevate is an AI-powered Resume Review and Interview Preparation platform built using **LangGraph**, **LangChain**, **OpenAI GPT-4o**, and **Streamlit**.

Upload your resume and receive:

✅ ATS Score Analysis  
✅ Resume Strengths & Weaknesses  
✅ Missing Skills Detection  
✅ Missing ATS Keywords  
✅ Improvement Suggestions  
✅ AI-Generated Interview Questions  
✅ Professional Resume Assessment

---

## 📸 Demo

![Elevate Screenshot](./assets/demo.png)

---

## ✨ Features

### 📄 Resume Parsing Agent
Extracts text from uploaded PDF resumes.

### 🧹 Resume Cleaner Agent
Cleans and normalizes resume content before analysis.

### 🔍 Resume Analyzer Agent
Identifies:

- Strengths
- Weaknesses
- Missing Skills
- Overall Assessment

### 🤖 ATS Agent
Evaluates:

- ATS Score
- Missing Keywords
- ATS Weaknesses
- Improvement Suggestions

### 🎯 Interview Coach Agent
Generates personalized interview questions based on:

- Skills
- Experience
- Resume Content

### 📋 Report Agent
Combines all AI insights into a final professional report.

---
<img width="1911" height="1032" alt="image" src="https://github.com/user-attachments/assets/79b965fb-3aeb-40a8-8cd7-6e7696eb5b10" />
<img width="1918" height="1007" alt="image" src="https://github.com/user-attachments/assets/2e66ea2d-5bce-4e35-82b1-7d7dbe0888fb" />


## 🏗️ Architecture

```text
Resume PDF
    │
    ▼
Parser Agent
    │
    ▼
Cleaner Agent
    │
    ├────────────► ATS Agent
    │
    └────────────► Analyzer Agent
                         │
                         ▼
                 Interview Agent
                         │
                         ▼
                   Report Agent
                         │
                         ▼
                   Final Output
```

---

## 🛠️ Tech Stack

### Frontend

- Streamlit

### AI Framework

- LangChain
- LangGraph

### LLM

- OpenAI GPT-4o-mini

### Observability

- LangSmith

### PDF Processing

- PyPDF

---

## 📂 Project Structure

```text
AI-Resume-Reviewer/
│
├── agents/
│   ├── parser_agent.py
│   ├── cleaner_agent.py
│   ├── analyzer_agent.py
│   ├── ats_agent.py
│   ├── interview_agent.py
│   └── report_agent.py
│
├── graph/
│   ├── graph.py
│   └── state.py
│
├── components/
│   ├── hero.py
│   ├── ats_section.py
│   ├── analysis_section.py
│   └── interview_section.py
│
├── utils/
│   ├── pdf_loader.py
│   └── llm.py
│
├── app.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/harshitmadnani/AI-Resume-Review.git

cd AI-Resume-Review
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Environment

#### Windows

```bash
.venv\Scripts\activate
```

#### Mac/Linux

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_key

LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_key
LANGCHAIN_PROJECT=AI-Resume-Reviewer
```

---

## ▶️ Run Locally

```bash
streamlit run app.py
```

Application runs at:

```text
http://localhost:8501
```

---

## 📊 LangSmith Tracing

This project integrates LangSmith for:

- Workflow Visualization
- Token Usage Tracking
- Cost Monitoring
- Agent Debugging

---

## 🎯 Future Enhancements

- Resume Rewriter Agent
- Cover Letter Generator
- LinkedIn Profile Optimizer
- Job Match Scoring
- Resume Version Comparison
- Voice Interview Simulator
- Multi-Language Support

---

## 👨‍💻 Author

**Harshit Madnani**

Software Engineer | MERN Stack Developer | AI Engineer

GitHub:
https://github.com/harshitmadnani

LinkedIn:
https://www.linkedin.com/in/harshitmadnani

---

## ⭐ Support

If you found this project useful:

⭐ Star the repository

🍴 Fork the project

📢 Share it with others

---

## License

MIT License

Copyright (c) 2026 Harshit Madnani
