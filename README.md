Autonomous Insurance Claims Processing Agent

AI-powered FNOL (First Notice of Loss) claims processing system built using Python and Streamlit.

This application extracts important insurance claim details from uploaded PDF documents, validates mandatory fields, applies routing rules, and generates structured JSON output for downstream workflows.

Features
Upload FNOL PDF documents
Extract insurance claim fields automatically
Detect missing mandatory fields
Apply intelligent routing logic
Generate structured JSON output
Download processed results
Simple Streamlit web interface
Business Rules Implemented

The application routes claims based on the following conditions:

Rule	Route
Estimated Damage < $25,000	Fast-track
Missing Mandatory Fields	Manual Review
Description contains keywords like fraud, staged, inconsistent	Investigation Flag
Claim Type = Injury	Specialist Queue

Mandatory Fields Extracted
Policy Information
Policy Number
Policyholder Name
Effective Dates

Incident Information
Date
Time
Location
Description

Involved Parties
Claimant
Third Parties
Contact Details

Asset Details
Asset Type
Asset ID
Estimated Damage

Additional Fields
Claim Type
Attachments
Initial Estimate

Tech Stack
Python
Streamlit
PDFPlumber
PyPDF2
Regex-based Extraction
JSON Processing

Project Structure
insurance-agent/
│
├── app.py
├── requirements.txt
├── sample_pdfs/
├── outputs/
└── README.md


Installation

Clone the repository:
git clone https://github.com/shanmukha599/insurance-agent.git
cd insurance-agent

Install dependencies:
pip install -r requirements.txt

Run the application:
python -m streamlit run app.py

Sample Output
</> JSON
{
  "extractedFields": {
    "policy_number": "POL-TX-2025-778821",
    "policyholder_name": "James Michael Carter",
    "estimated_damage": "$18,450"
  },
  "missingFields": [],
  "recommendedRoute": "Fast-track",
  "reasoning": "Estimated damage is below $25,000 and all mandatory fields are present."
}

SCREEN SHOTS OF UI
<img width="1906" height="502" alt="image" src="https://github.com/user-attachments/assets/0969bca4-25b5-4dde-91bd-8d6937c9c8ad" />

<img width="1808" height="768" alt="image" src="https://github.com/user-attachments/assets/f29270ae-570d-4d70-ad3e-b107cd114ddb" />
