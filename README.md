# Mini Recon AI — AI-Powered Trade Reconciliation Engine

A lightweight, end-to-end reconciliation system that compares financial trade records, detects mismatches, generates AI explanations, and allows exception resolution through a simple and professional dashboard.

This project demonstrates real-world data operations, exception management, workflow automation, and AI-assisted analysis.

---

# 🎥 Demo Video

https://github.com/gantumurbattumur/mini-recon-ai/blob/main/demo-video.mov
---

# 🖼 Screenshots

### Generated Dummy Files - Slight Differences
### Custodian File
![screenshot1](screenshots/custodian_ss.png)
### Internal Book File
![screenshot1](screenshots/internal_book_ss.png)

### Dashboard — Reconciliation Results  
![screenshot1](screenshots/reconciliation.png)

### AI Explanations — Batch Insights  
![screenshot2](screenshots/ai-explanation.png)

---

# 🧠 Why I Built This Project

In financial systems, trade records often exist in two places:

- a custodian or external source  
- an internal accounting or portfolio system  

These records must match. When they don’t, analysts need to:

- identify mismatches  
- determine the root cause  
- take corrective action  
- document why the issue happened  
- ensure no exception is missed  

This process is usually manual and repetitive.

### I built this project to demonstrate:

- understanding of reconciliation workflows  
- backend problem-solving  
- frontend dashboards for operational tools  
- fast batch AI usage for real business tasks  
- clean, explainable workflows  
- full-stack engineering from data → AI → UI  

---

# 🎯 Project Goals

The objective is not to create a full enterprise product.  
The goal is to recreate a **simplified but realistic** workflow:

### **1. Reconciliation**
Load two datasets and compare:

- amount mismatches  
- missing trades in internal system  
- missing trades in external source  

### **2. Exception Generation**
Each mismatch becomes an exception requiring review.

### **3. AI-Assisted Insights**
A single batch AI request produces:

- short cause (1 sentence)  
- short recommended action (1 sentence)  

### **4. Exception Resolution**
A resolved exception should disappear and not regenerate.

### **5. Clean Dashboard**
Easy-to-read UI with:

- category badges  
- severity levels  
- AI explanation fields  
- resolve buttons  

---

# 🧩 Solution Overview

### **Problem:**
Reconciling financial data is tedious, repetitive, and requires human interpretation of mismatches.

### **Solution:**
A small but functional system that:

- reads two CSV trade files  
- finds mismatches automatically  
- classifies exception types  
- uses batch AI to generate short, useful explanations  
- allows exception resolution from the UI  
- prevents resolved issues from reappearing  
- displays everything cleanly with visual indicators  

### **Impact:**
This significantly reduces manual work and demonstrates:

- backend logic  
- frontend interaction  
- AI integration  
- full workflow automation  
- data engineering mindset  

---

# 🔧 Tech Stack

### **Frontend**
- HTML  
- CSS (modern badges, clean UI)  
- JavaScript (dynamic table rendering)  

### **Backend**
- FastAPI  
- Python  
- Pandas for reconciliation logic  

### **AI Layer**
- Gemini 2.0 Flash  
- Batch JSON output  
- Dotenv for secure API loading  

### **Other**
- CORS enabled  
- In-memory state for resolved exceptions  

---

# 📁 Project Structure



## 🚀 Running Locally

### Backend
` cd backend`

`uvicorn main:app --reload`

### Frontend
`cd frontend`

`python -m http.server 3000`