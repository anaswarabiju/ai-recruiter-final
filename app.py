from flask import Flask, request, jsonify, render_template
import os

from services.parser import parse_pdf_resume
from services.matcher import match_candidate_to_jd
from services.mailer import send_email
import re
import webbrowser
from threading import Timer

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads/'

# Global in-memory "database" to track candidate status
CANDIDATE_STATES = {}

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/candidate')
def candidate_page():
    return render_template('candidate.html')

@app.route('/api/upload', methods=['POST'])
def upload_files():
    if 'resume' not in request.files or 'jd' not in request.form:
        return jsonify({'error': 'Missing resume or JD'}), 400
    
    resume_file = request.files['resume']
    jd_text = request.form['jd']
    
    if resume_file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
        
    resume_path = os.path.join(app.config['UPLOAD_FOLDER'], resume_file.filename)
    resume_file.save(resume_path)
    
    # Process
    resume_text = parse_pdf_resume(resume_path)
    match_result = match_candidate_to_jd(jd_text, resume_text)
    
    # Extract Email from Resume using Regex
    candidate_email = "Not Found"
    email_match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', resume_text)
    if email_match:
        candidate_email = email_match.group(0)
        
    # Send Shortlist Email if Score >= 70
    print(f"DEBUG: Score={match_result.get('score', 0)}, Extracted Email='{candidate_email}'")
    if match_result.get('score', 0) >= 70 and candidate_email != "Not Found":
        CANDIDATE_STATES[candidate_email] = {'status': 'waiting', 'data': None}
        score_val = match_result.get('score', 0)
        subject = "You've been shortlisted! Next Steps"
        body = f"""
        <h2>Congratulations!</h2>
        <p>Your resume has been shortlisted for the position.</p>
        <p>Please complete this short automated questionnaire so we can evaluate your interest:</p>
        <p><a href="http://127.0.0.1:5001/candidate?email={candidate_email}&match_score={score_val}">Click here to complete the Questionnaire</a></p>
        <p>Best regards,<br>AI Talent Agent</p>
        """
        send_email(candidate_email, subject, body)
    elif match_result.get('score', 0) < 70 and candidate_email != "Not Found":
        CANDIDATE_STATES[candidate_email] = {'status': 'rejected', 'data': None}
        subject = "Update on your application"
        body = f"""
        <h2>Thank you for applying</h2>
        <p>We appreciate you taking the time to apply for our open position.</p>
        <p>While your skills are impressive, we are moving forward with candidates whose backgrounds more closely match our current technical requirements.</p>
        <p>We wish you the best of luck in your job search!</p>
        <br>
        <p>Best regards,<br>AI Talent Agent</p>
        """
        send_email(candidate_email, subject, body)
        
    return jsonify({
        'status': 'success',
        'match_result': match_result,
        'candidate_email': candidate_email
    })

@app.route('/api/evaluate_interest', methods=['POST'])
def evaluate_interest():
    data = request.json
    actively_looking = data.get('actively_looking', 'No')
    interested = data.get('interested', 'No')
    join_immediately = data.get('join_immediately', 'No')
    match_score = float(data.get('match_score', 0))
    
    # Calculate Interest Score
    interest_score = 0
    if actively_looking == "Yes": interest_score += 20
    if interested == "Yes": interest_score += 50
    if join_immediately == "Yes": interest_score += 20
    
    # Calculate Final Score
    final_score = (0.6 * match_score) + (0.4 * interest_score)
    final_score = round(final_score, 1)
    
    # Final Decision Logic
    if match_score < 70:
        final_status = "Rejected"
    elif interest_score < 70:
        final_status = "Not Interested"
    else:
        final_status = "Interview Invite"
        
    send_interview_email = (match_score >= 70 and interest_score >= 70)
    candidate_email = data.get('candidate_email')
    
    if send_interview_email and candidate_email and candidate_email != "Not Found":
        subject = "Interview Invitation!"
        body = f"""
        <h2>Great News!</h2>
        <p>Based on your excellent background and interest, we would love to invite you for an interview.</p>
        <p>Please reply to this email with your availability for next week.</p>
        <br>
        <p>Best regards,<br>AI Talent Agent</p>
        """
        send_email(candidate_email, subject, body)
    
    final_result_data = {
        'interest_score': interest_score,
        'final_score': final_score,
        'final_status': final_status,
        'send_interview_email': send_interview_email
    }

    # Update Global State
    if candidate_email:
        CANDIDATE_STATES[candidate_email] = {
            'status': 'completed',
            'data': final_result_data
        }

    return jsonify(final_result_data)

@app.route('/api/candidate_status/<email>', methods=['GET'])
def get_candidate_status(email):
    state = CANDIDATE_STATES.get(email, {'status': 'not_found', 'data': None})
    return jsonify(state)

def open_browser():
    webbrowser.open_new('http://127.0.0.1:5001/')

if __name__ == '__main__':
    # Add a slight delay to ensure the server starts before the browser opens
    Timer(1, open_browser).start()
    app.run(debug=True, port=5001)
