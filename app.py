import streamlit as st
import pdfplumber
import json
import re
from io import StringIO

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="Autonomous Insurance Claims Agent",
    page_icon="🚗",
    layout="wide"
)

# ---------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------

st.markdown("""
<style>

.main {
    background-color: #f5f7fb;
}

.block-container {
    padding-top: 2rem;
}

.title-style {
    font-size: 38px;
    font-weight: bold;
    color: #1f2937;
}

.subtitle-style {
    font-size: 18px;
    color: #4b5563;
    margin-bottom: 20px;
}

.result-box {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #d1d5db;
    margin-top: 20px;
}

.route-box {
    padding: 20px;
    border-radius: 12px;
    font-size: 22px;
    font-weight: bold;
    text-align: center;
    margin-top: 20px;
}

.fasttrack {
    background-color: #dcfce7;
    color: #166534;
}

.manual {
    background-color: #fef3c7;
    color: #92400e;
}

.investigation {
    background-color: #fee2e2;
    color: #991b1b;
}

.specialist {
    background-color: #dbeafe;
    color: #1d4ed8;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# HEADER
# ---------------------------------------------------

st.markdown(
    '<div class="title-style">🚗 Autonomous Insurance Claims Processing Agent</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle-style">Upload FNOL PDF documents and automatically process insurance claims.</div>',
    unsafe_allow_html=True
)

# ---------------------------------------------------
# PDF TEXT EXTRACTION
# ---------------------------------------------------

def extract_text_from_pdf(uploaded_file):

    full_text = ""

    with pdfplumber.open(uploaded_file) as pdf:

        for page in pdf.pages:

            text = page.extract_text()

            if text:
                full_text += text + "\n"

    return full_text

# ---------------------------------------------------
# FIELD EXTRACTION
# ---------------------------------------------------

def find_value(pattern, text):

    match = re.search(pattern, text, re.IGNORECASE)

    if match:
        return match.group(1).strip()

    return None


def extract_fields(text):

    extracted_fields = {

        "Policy Number":
            find_value(r"Policy Number[:\-]\s*(.*)", text),

        "Policyholder Name":
            find_value(r"Policyholder Name[:\-]\s*(.*)", text),

        "Effective Dates":
            find_value(r"Effective Dates[:\-]\s*(.*)", text),

        "Date":
            find_value(r"Date[:\-]\s*(.*)", text),

        "Time":
            find_value(r"Time[:\-]\s*(.*)", text),

        "Location":
            find_value(r"Location[:\-]\s*(.*)", text),

        "Description":
            find_value(r"Description[:\-]\s*(.*)", text),

        "Claimant":
            find_value(r"Claimant[:\-]\s*(.*)", text),

        "Third Parties":
            find_value(r"Third Parties[:\-]\s*(.*)", text),

        "Contact Details":
            find_value(r"Contact Details[:\-]\s*(.*)", text),

        "Asset Type":
            find_value(r"Asset Type[:\-]\s*(.*)", text),

        "Asset ID":
            find_value(r"Asset ID[:\-]\s*(.*)", text),

        "Estimated Damage":
            find_value(r"Estimated Damage[:\-]\s*\$?([\d,]+)", text),

        "Claim Type":
            find_value(r"Claim Type[:\-]\s*(.*)", text),

        "Attachments":
            find_value(r"Attachments[:\-]\s*(.*)", text),

        "Initial Estimate":
            find_value(r"Initial Estimate[:\-]\s*\$?([\d,]+)", text),
    }

    return extracted_fields

# ---------------------------------------------------
# VALIDATION
# ---------------------------------------------------

MANDATORY_FIELDS = [

    "Policy Number",
    "Policyholder Name",
    "Effective Dates",
    "Date",
    "Time",
    "Location",
    "Description",
    "Claimant",
    "Third Parties",
    "Contact Details",
    "Asset Type",
    "Asset ID",
    "Estimated Damage",
    "Claim Type",
    "Attachments",
    "Initial Estimate"
]


def validate_fields(extracted_fields):

    missing_fields = []

    for field in MANDATORY_FIELDS:

        value = extracted_fields.get(field)

        if value is None or value == "":
            missing_fields.append(field)

    return missing_fields

# ---------------------------------------------------
# ROUTING LOGIC
# ---------------------------------------------------

def route_claim(extracted_fields, missing_fields):

    description = str(
        extracted_fields.get("Description", "")
    ).lower()

    claim_type = str(
        extracted_fields.get("Claim Type", "")
    ).lower()

    estimated_damage = extracted_fields.get(
        "Estimated Damage"
    )

    # Missing fields
    if len(missing_fields) > 0:

        return (
            "Manual Review",
            f"Missing mandatory fields: {', '.join(missing_fields)}"
        )

    # Fraud keywords
    suspicious_words = [
        "fraud",
        "inconsistent",
        "staged"
    ]

    for word in suspicious_words:

        if word in description:

            return (
                "Investigation Flag",
                f"Suspicious keyword detected: '{word}'"
            )

    # Injury claims
    if claim_type.lower() == "injury":

        return (
            "Specialist Queue",
            "Claim type identified as injury"
        )

    # Fast-track
    try:

        damage_amount = int(
            estimated_damage.replace(",", "")
        )

        if damage_amount < 25000:

            return (
                "Fast-track",
                "Estimated damage below $25,000"
            )

    except:
        pass

    return (
        "Standard Review",
        "Default routing applied"
    )

# ---------------------------------------------------
# FILE UPLOAD
# ---------------------------------------------------

uploaded_file = st.file_uploader(
    "📄 Upload FNOL PDF File",
    type=["pdf"]
)

# ---------------------------------------------------
# PROCESS BUTTON
# ---------------------------------------------------

if uploaded_file is not None:

    if st.button("🚀 Process Claim"):

        with st.spinner("Processing claim document..."):

            pdf_text = extract_text_from_pdf(uploaded_file)

            extracted_fields = extract_fields(pdf_text)

            missing_fields = validate_fields(extracted_fields)

            recommended_route, reasoning = route_claim(
                extracted_fields,
                missing_fields
            )

            final_output = {

                "extractedFields": extracted_fields,

                "missingFields": missing_fields,

                "recommendedRoute": recommended_route,

                "reasoning": reasoning
            }

        st.success("Claim Processed Successfully")

        # -------------------------------------------
        # ROUTE DISPLAY
        # -------------------------------------------

        route_class = "manual"

        if recommended_route == "Fast-track":
            route_class = "fasttrack"

        elif recommended_route == "Investigation Flag":
            route_class = "investigation"

        elif recommended_route == "Specialist Queue":
            route_class = "specialist"

        st.markdown(
            f"""
            <div class="route-box {route_class}">
                Recommended Route: {recommended_route}
            </div>
            """,
            unsafe_allow_html=True
        )

        # -------------------------------------------
        # REASONING
        # -------------------------------------------

        st.subheader("🧠 Reasoning")

        st.info(reasoning)

        # -------------------------------------------
        # JSON OUTPUT
        # -------------------------------------------

        st.subheader("📦 JSON Output")

        st.json(final_output)

        # -------------------------------------------
        # DOWNLOAD BUTTON
        # -------------------------------------------

        json_data = json.dumps(
            final_output,
            indent=4
        )

        st.download_button(
            label="⬇ Download JSON",
            data=json_data,
            file_name="claim_output.json",
            mime="application/json"
        )

        # -------------------------------------------
        # RAW TEXT
        # -------------------------------------------

        with st.expander("📄 View Extracted PDF Text"):

            st.text_area(
                "PDF Content",
                pdf_text,
                height=300
            )