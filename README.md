# AI Talent Agent 🚀

An end-to-end, automated AI recruitment pipeline that screens resumes, calculates deterministic match scores, and automates candidate engagement via email.

## 🌟 Features
*   **PDF Resume Parsing:** Automatically extracts text and candidate email addresses using Regex.
*   **Deterministic Matching Engine:** Calculates an exact `(matched_skills / total_skills) * 100` score based on the Job Description, bypassing expensive LLM APIs.
*   **Automated Email Pipeline:** Sends automated Shortlisting or Rejection emails directly via Gmail SMTP based on the calculated score.
*   **Candidate Portal:** A dedicated, dynamically generated web page where shortlisted candidates confirm their availability.
*   **Real-Time Tracking Dashboard:** The Recruiter Dashboard automatically updates via background polling the exact second a candidate submits their responses.

## 🛠️ Local Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd "new ai recruiter"
   ```

2. **Set up the virtual environment:**
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables:**
   Create a `.env` file in the root directory and add your Gmail credentials (use a Google App Password, not your real password):
   ```ini
   SENDER_EMAIL="your_email@gmail.com"
   SENDER_PASSWORD="your_app_password_here"
   ```

5. **Run the Application:**
   ```bash
   python app.py
   ```
   Open your browser to `http://127.0.0.1:5001`.

---

## 🏗️ Architecture & Logic

### Architecture Diagram
```mermaid
graph TD;
    A[Recruiter Uploads JD & Resume] --> B(Parser extracts Email & Text);
    B --> C{Matching Engine};
    C -- Score >= 70% --> D[Shortlisted];
    C -- Score < 70% --> E[Rejected];
    E --> F[Send Rejection Email];
    D --> G[Send Shortlist Email with Link];
    G --> H[Candidate Opens Link];
    H --> I[Candidate Submits Questionnaire];
    I --> J{Final Evaluation};
    J --> K[Update Recruiter Dashboard via Polling];
    J --> L[Send Interview Invite Email];
```

### Scoring Logic
1. **Match Score (Base):** The required skills from the Job Description are cross-referenced with the resume text. 
   `Formula: (Number of Matched Skills / Total Required Skills) * 100`
2. **Interest Score:** If shortlisted, the candidate answers 3 questions:
   - Actively looking? (+20 points)
   - Interested in role? (+50 points)
   - Join immediately? (+20 points)
3. **Final Score:** `(0.6 * Match Score) + (0.4 * Interest Score)`
   - If Final Score & Interest Score >= 70, the candidate is automatically sent an Interview Invitation.

---

## 📥 Sample Inputs & Outputs

**Sample Input:**
- **Job Description Skills:** Python, Machine Learning, React, Cloud Architecture, Flask, SQL
- **Resume (`sample_resume.pdf`):** Contains exact matching skills and the email `anaswara.ec2125@saintgits.org`.

**Sample Outputs:**
1. **Match Output:** 100% Match Score generated instantly.
2. **Email Output (Shortlist):** Candidate receives an automated email containing a dynamic tracking link.
3. **Dashboard Output:** Recruiter sees "Automated Email Sent. Waiting for response..."
4. **Final Output:** Recruiter dashboard updates in real-time to "Candidate Responded" upon submission.
