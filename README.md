# 🚀 GenAI Job Hunter – Multi-Agent Job Discovery System

A **production-style GenAI application** that automatically searches, filters, analyzes, and **ranks real job opportunities** using **LangGraph**, **LangChain (LCEL)**, and **Groq LLMs**.

This system avoids job aggregators, extracts skills from real company career pages, and ranks jobs based on **personal skill relevance**.

---

## 🎯 Problem Statement

Job seekers waste time browsing:
- Aggregator sites (Indeed, Glassdoor, etc.)
- Duplicate or irrelevant job postings
- Low-quality listings

### ❌ Problems with traditional job search
- No personalization
- Too many aggregator pages
- No intelligent ranking
- Manual effort every day

---

## ✅ Solution

**GenAI Job Hunter** solves this by:

✔ Searching **company career pages only**  
✔ Scraping real job descriptions  
✔ Using **LLMs to understand job content**  
✔ Ranking jobs based on **user skills**  
✔ Running as a **multi-agent system**  

---

## 🧠 System Architecture

Streamlit UI
↓
LangGraph (Agent Orchestration)
↓
Search Agent
↓
Scraper Agent
↓
AI Analyst Agent (LangChain + Groq)
↓
Scoring Agent
↓
Ranked Job Results

yaml
Copy code

---

## 🤖 Agents Overview

### 🔍 Search Agent
- Uses DuckDuckGo (free)
- Finds job links from **company career pages**
- Filters out aggregator domains

### 📄 Scraper Agent
- Fetches job page HTML
- Extracts clean visible text
- Handles timeouts and failures safely

### 🤖 AI Analyst Agent (LangChain)
- Built using **LangChain LCEL**
- Uses **Groq LLM**
- Determines:
  - Real job vs aggregator
  - Required skills
  - Short job summary

### 🎯 Scoring Agent
- Matches job skills with user skills
- Calculates relevance score (0–100)
- Sorts jobs by best match

---

## 🧩 Technologies Used

| Category | Tools |
|--------|------|
| Frontend | Streamlit |
| LLM | Groq (LLaMA 3.1) |
| GenAI Framework | LangChain (LCEL) |
| Agent Orchestration | LangGraph |
| Search | DuckDuckGo |
| Scraping | Requests, BeautifulSoup |
| Language | Python |

---

## 📁 Project Structure

genai-job-hunter/
│
├── app.py # Streamlit UI
├── job_graph.py # LangGraph orchestration
├── requirements.txt
├── .env
│
└── agents/
├── search_agent.py
├── scraper_agent.py
├── ai_analyst_agent.py
└── scoring_agent.py

yaml
Copy code

---

## ▶️ How to Run Locally

### 1️⃣ Clone Repository
```bash
git clone https://github.com/your-username/genai-job-hunter.git
cd genai-job-hunter
2️⃣ Create Virtual Environment
bash
Copy code
python -m venv jobbb
jobbb\Scripts\activate   # Windows
3️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt
4️⃣ Add Environment Variable
Create a .env file:

env
Copy code
GROQ_API_KEY=your_groq_api_key_here
5️⃣ Run Application
bash
Copy code
streamlit run app.py
✨ Features
✅ Free & API-key minimal setup

✅ Real job detection (no aggregators)

✅ Skill extraction using LLMs

✅ Personalized job ranking

✅ Modular agent-based design

✅ Modern LangChain LCEL usage

📌 Resume Highlights
You can confidently write:

Built a multi-agent GenAI job discovery system using LangGraph and LangChain that scrapes company career pages, extracts skills using LLMs, and ranks jobs based on personalized relevance scoring.

🚀 Future Enhancements
⏰ 24-hour job tracking

💾 Save jobs to CSV / DB

⚡ Parallel agent execution

🌐 Deployment on Streamlit Cloud

🧠 User profile memory

👨‍💻 Author
Kishore Kannan
AI / ML Engineer | GenAI Enthusiast

GitHub: https://github.com/Kishorekannann82

YouTube: Kishorelytics