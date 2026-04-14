# 🚀 AI Job Recommender System

An intelligent web application that analyzes user resumes using AI and recommends relevant job opportunities from platforms like Indeed and Naukri.

---

## 📌 Overview

The **AI Job Recommender System** helps users:

* Upload their resume (PDF)
* Get AI-based insights (summary, skill gaps, roadmap)
* Receive personalized job recommendations

This system combines **Natural Language Processing (NLP)** and **AI models** to bridge the gap between user skills and job requirements.

---

## ✨ Features

### 📄 Resume Analysis

* Extract text from PDF resumes
* Generate structured summary using AI
* Identify key skills, education, and experience

### 🛠️ Skill Gap Detection

* Detect missing skills based on industry trends
* Suggest improvements to enhance job readiness

### 🚀 Career Roadmap

* Recommend:

  * Skills to learn
  * Certifications
  * Career progression steps

### 💼 Job Recommendations

* Fetch jobs from:

  * Indeed
  * Naukri
* Display:

  * Job title
  * Company name
  * Location
  * Salary (if available)
  * Apply link

### 🎨 Modern UI

* Built with Streamlit
* Tab-based dashboard:

  * Summary
  * Skill Gaps
  * Roadmap
  * Jobs

---

## 🧠 System Architecture

```
Resume Upload → Text Extraction → AI Analysis → Keyword Generation → Job Fetching → Job Recommendations
```

---

## 🛠️ Tech Stack

### Frontend

* Streamlit

### Backend

* Python

### AI / NLP

* OpenAI API (for resume analysis)
* PDF parsing libraries

### APIs

* Indeed Jobs API (via Apify)
* Naukri Jobs API

---

## 📂 Project Structure

```
project/
│── app.py
│── src/
│   ├── helper.py        # Resume parsing & AI calls
│   ├── job_api.py       # Job fetching functions
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/ai-job-recommender.git
cd ai-job-recommender
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```
OPENAI_API_KEY=your_api_key
APIFY_API_TOKEN=your_apify_token
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

---

## 📊 Workflow

1. Upload Resume
2. AI analyzes resume
3. Generates:

   * Summary
   * Skill gaps
   * Roadmap
4. Extracts job keywords
5. Fetches jobs from APIs
6. Displays recommendations

---

## 🚀 Future Improvements

* 🔥 Job match scoring (AI-based ranking)
* 🔥 Resume improvement suggestions
* 🔥 Chatbot for career guidance
* 🔥 Multi-location job filtering
* 🔥 Save & bookmark jobs

---

## 🤝 Contributing

Contributions are welcome!
Feel free to fork the repo and submit a pull request.

---



## 👨‍💻 Author

**Pulkit Chopra**
B.Tech AI & Data Science

---

## ⭐ Acknowledgements

* OpenAI for AI capabilities
* Apify for job scraping APIs
* Streamlit for rapid UI development

---
