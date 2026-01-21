import streamlit as st
import random
import time
from datetime import datetime

# --- CONFIGURATION & STYLING ---
st.set_page_config(
    page_title="LifeLink India | Centralized Organ Coordination",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS to match the premium React UI
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }
    
    .main { background-color: #F5F1EE; }
    
    /* Header Styles */
    .nav-header {
        background-color: #2CA4CE;
        padding: 1.5rem;
        border-radius: 0 0 30px 30px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    /* Card Styles */
    .clinical-card {
        background-color: white;
        padding: 2rem;
        border-radius: 40px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.05);
        border: 1px solid #e2e8f0;
    }
    
    /* Match Score Circle */
    .match-circle {
        border: 10px solid #f1f5f9;
        border-top: 10px solid #00A29E;
        border-radius: 50%;
        width: 200px;
        height: 200px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto;
        font-size: 3rem;
        font-weight: 800;
        color: #1e293b;
    }
    
    /* Chat Bubbles */
    .bubble-ai {
        background-color: white;
        color: #475569;
        padding: 12px 16px;
        border-radius: 24px 24px 24px 4px;
        border: 1px solid #f1f5f9;
        margin-bottom: 10px;
        font-size: 0.85rem;
    }
    .bubble-user {
        background-color: #006FB7;
        color: white;
        padding: 12px 16px;
        border-radius: 24px 24px 4px 24px;
        margin-bottom: 10px;
        text-align: right;
        font-size: 0.85rem;
        margin-left: 20%;
    }
    </style>
""", unsafe_allow_html=True)

# --- LOCAL KNOWLEDGE ENGINE DATA ---
LOCAL_KNOWLEDGE_BASE = [
    {
        "category": "meld",
        "keywords": ['meld', 'score', 'urgency', 'priority', 'liver'],
        "responses": [
            "The MELD (Model for End-Stage Liver Disease) score ranges from 6 to 40. A higher score indicates a more urgent need for a transplant. Our system uses this to prioritize patients automatically.",
            "MELD is the standard for liver allocation. It ensures that the sickest patients receive organs first based on clinical lab values."
        ]
    },
    {
        "category": "hla",
        "keywords": ['hla', 'genetic', 'dna', 'match', 'compatibility', 'rejection'],
        "responses": [
            "HLA (Human Leukocyte Antigen) markers are genetic proteins. A higher match between donor and recipient significantly lowers rejection risk.",
            "Our AI analyzes HLA genotyping to predict how well the recipient's immune system will accept the organ."
        ]
    },
    {
        "category": "pledge",
        "keywords": ['pledge', 'register', 'donor card', 'aadhar', 'sign up'],
        "responses": [
            "Pledging via LifeLink registers your intent with NOTTO. After submission, you'll receive a digital Donor Card. Note: Next-of-kin consent is still required in India.",
            "You can pledge in the 'Donor Pledge' tab. It links to the national registry and takes less than 2 minutes."
        ]
    },
    {
        "category": "logistics",
        "keywords": ['ischemia', 'time', 'logistics', 'transport', 'expiry', 'ambulance', 'flight'],
        "responses": [
            "Cold Ischemia Time is critical. Hearts remain viable for 4-6 hours, kidneys up to 36. Our system triggers immediate transport coordination once a match is locked.",
            "We minimize organ wastage by calculating the fastest routes for Air and Ground units in real-time."
        ]
    }
]

# --- SESSION STATE INITIALIZATION ---
if 'view' not in st.session_state:
    st.session_state.view = 'home'
if 'notifications' not in st.session_state:
    st.session_state.notifications = [
        {"id": 1, "text": "Urgent: Kidney match found for Sarah Johnson (94%)", "time": "2m ago", "type": 'urgent'},
        {"id": 2, "text": "Donor D-8821 verified by National Registry", "time": "1h ago", "type": 'update'},
        {"id": 3, "text": "Logistics: Air ambulance scheduled for Zone A", "time": "3h ago", "type": 'logistics'}
    ]
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = [{"role": "ai", "content": "Hello! I'm your LifeLink Assistant. Ask me about match scores, clinical data, or how to pledge."}]
if 'recipient' not in st.session_state:
    st.session_state.recipient = {"name": "", "age": 0, "bloodType": "O", "organNeeded": "Kidney", "meldScore": 6, "distance": 45}

# --- LOGIC FUNCTIONS ---

def get_ai_response(query):
    input_text = query.lower()
    # Search categories
    for item in LOCAL_KNOWLEDGE_BASE:
        if any(keyword in input_text for keyword in item['keywords']):
            return random.choice(item['responses'])
    
    # Context-aware logic
    if any(k in input_text for k in ['status', 'score', 'match']):
        if st.session_state.recipient['name']:
            score = calculate_score()
            return f"Current Analysis for {st.session_state.recipient['name']}: The match score is {score}%. {'High probability match.' if score > 80 else 'Clinical review advised.'}"
        return "I'm ready to score. Please submit a patient's data in 'Recipient Info' to see live results."
    
    return "I'm specializing in LifeLink coordination. Try asking about MELD scores, donor organs, or how to pledge."

def calculate_score():
    # Matching the exact React scoring logic
    if not st.session_state.recipient['name']:
        return 0
    
    score = 0
    # Simulated gate checks
    urgency_pts = round(((st.session_state.recipient['meldScore'] - 6) / 34) * 40)
    hla_pts = 22
    logi_pts = 20 if st.session_state.recipient['distance'] < 100 else 10
    size_pts = 12
    
    return urgency_pts + hla_pts + logi_pts + size_pts

def add_notification(text, type='update'):
    new_notif = {"id": time.time(), "text": text, "time": "Just now", "type": type}
    st.session_state.notifications.insert(0, new_notif)

# --- VIEW: HOME ---
def home_view():
    st.markdown("""
        <div style="background-color: #2CA4CE; padding: 100px 40px; border-radius: 40px; color: white; margin-bottom: 40px; text-align: center;">
            <h1 style="font-size: 4rem; font-weight: 800; line-height: 1;">One Donor Can Help <br> Transform Upto 8 Lives</h1>
            <p style="font-size: 1.2rem; opacity: 0.9; margin: 20px 0;">Centralized Coordination for a New Beginning</p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.image("https://www.organindia.org/wp-content/uploads/2022/07/organ-support.jpg", use_container_width=True)
    with col2:
        st.markdown("<h2 style='color: #006FB7; font-weight: 800;'>Centralized Coordination</h2>", unsafe_allow_html=True)
        st.write("LifeLink provides a unified support system for those in need, ensuring clinical data and logistics are synchronized in real-time. We eliminate bureaucracy to save time and organs.")
        if st.button("Read More Story"):
            st.info("Expanded story section coming soon.")

# --- VIEW: PLEDGE ---
def pledge_view():
    st.markdown("<h1 style='text-align: center; color: #1e293b;'>Donor Pledge Registry</h1>", unsafe_allow_html=True)
    with st.container():
        st.markdown('<div class="clinical-card">', unsafe_allow_html=True)
        with st.form("pledge_form"):
            col1, col2 = st.columns(2)
            name = col1.text_input("Full Name (As per Aadhar)")
            aadhar = col2.text_input("Aadhar Number")
            
            organs = st.multiselect("Organs to Donate", ["Kidneys", "Heart", "Cornea", "Lungs", "Liver", "Pancreas", "All Organs"])
            
            submitted = st.form_submit_button("SUBMIT PLEDGE")
            if submitted:
                if name and aadhar:
                    add_notification(f"Pledge Registered: {name} successfully added to NOTTO.", "update")
                    st.success("Pledge Registered Successfully!")
                else:
                    st.error("Please fill all required fields.")
        st.markdown('</div>', unsafe_allow_html=True)

# --- VIEW: RECIPIENT APPLY ---
def recipient_view():
    st.markdown("<h1 style='text-align: center; color: #1e293b;'>Recipient Clinical Intake</h1>", unsafe_allow_html=True)
    with st.container():
        st.markdown('<div class="clinical-card">', unsafe_allow_html=True)
        with st.form("recipient_form"):
            col1, col2 = st.columns(2)
            r_name = col1.text_input("Patient Full Name")
            r_age = col2.number_input("Age", min_value=0, max_value=120)
            
            col3, col4, col5 = st.columns(3)
            r_blood = col3.selectbox("Blood Type", ["O", "A", "B", "AB"])
            r_meld = col4.slider("MELD Score (6-40)", 6, 40, 6)
            r_organ = col5.selectbox("Organ Needed", ["Kidney", "Liver", "Heart", "Lung"])
            
            history = st.text_area("Previous Health Status / Surgeries")
            
            submitted = st.form_submit_button("SUBMIT TO NATIONAL REGISTRY")
            if submitted:
                if r_name:
                    st.session_state.recipient = {
                        "name": r_name, "age": r_age, "bloodType": r_blood, 
                        "organNeeded": r_organ, "meldScore": r_meld, "distance": 45
                    }
                    add_notification(f"Waitlist Entry Created for {r_name}.", "update")
                    st.balloons()
                    st.success("Clinical Data Submitted. Redirecting to Dashboard...")
                    time.sleep(1)
                    st.session_state.view = 'hospital'
                    st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

# --- VIEW: HOSPITAL DASHBOARD ---
def hospital_view():
    col_alert, col_dash = st.columns([1, 2])
    
    with col_alert:
        st.markdown("<h3 style='color: #00A29E;'>Alert Center</h3>", unsafe_allow_html=True)
        for n in st.session_state.notifications:
            color = "#fee2e2" if n['type'] == 'urgent' else "#f0fdf4" if n['type'] == 'update' else "#e0f2fe"
            border = "#ef4444" if n['type'] == 'urgent' else "#22c55e" if n['type'] == 'update' else "#0ea5e9"
            st.markdown(f"""
                <div style="background-color: {color}; border-left: 5px solid {border}; padding: 10px; border-radius: 10px; margin-bottom: 10px;">
                    <p style="font-size: 0.8rem; font-weight: 700; margin: 0;">{n['text']}</p>
                    <p style="font-size: 0.7rem; opacity: 0.6; margin: 0;">{n['time']}</p>
                </div>
            """, unsafe_allow_html=True)
            
    with col_dash:
        st.markdown('<div class="clinical-card" style="text-align: center;">', unsafe_allow_html=True)
        if not st.session_state.recipient['name']:
            st.warning("Waiting for Clinical Intake. Please register a recipient first.")
        else:
            score = calculate_score()
            st.markdown(f'<div class="match-circle">{score}%</div>', unsafe_allow_html=True)
            st.markdown(f"<h2 style='margin-top: 20px;'>Patient: {st.session_state.recipient['name']}</h2>", unsafe_allow_html=True)
            
            # Breakdown Stats
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Urgency", f"{st.session_state.recipient['meldScore']} MELD")
            c2.metric("HLA Match", "22/25")
            c3.metric("Logistics", "20/20")
            c4.metric("Sizing", "12/15")
            
            if st.button("COORDINATE LOGISTICS", use_container_width=True):
                add_notification(f"Logistics Confirmed for {st.session_state.recipient['name']}.", "logistics")
                st.toast("Dispatching Air Ambulance...")
        st.markdown('</div>', unsafe_allow_html=True)

# --- SIDEBAR NAVIGATION & CHATBOT ---
with st.sidebar:
    st.image("https://www.organindia.org/wp-content/uploads/2022/06/logo-white.png", width=150)
    st.markdown("<h1 style='color: white;'>LifeLink</h1>", unsafe_allow_html=True)
    
    st.session_state.view = st.radio("Navigation", 
        ["Awareness", "Donor Pledge", "Recipient Info", "Hospital Dash"],
        index=["home", "pledge", "recipient", "hospital"].index(st.session_state.view)
    )
    # Mapping radio selection back to view state
    view_map = {"Awareness": "home", "Donor Pledge": "pledge", "Recipient Info": "recipient", "Hospital Dash": "hospital"}
    st.session_state.view = view_map[st.session_state.view]

    st.divider()
    st.markdown("### Clinical AI Core")
    
    # Chat Container
    chat_container = st.container(height=300)
    for msg in st.session_state.chat_history:
        role_class = "bubble-ai" if msg["role"] == "ai" else "bubble-user"
        chat_container.markdown(f'<div class="{role_class}">{msg["content"]}</div>', unsafe_allow_html=True)
        
    if prompt := st.chat_input("Ask about MELD or law..."):
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        response = get_ai_response(prompt)
        st.session_state.chat_history.append({"role": "ai", "content": response})
        st.rerun()

# --- MAIN RENDER ---
if st.session_state.view == 'home':
    home_view()
elif st.session_state.view == 'pledge':
    pledge_view()
elif st.session_state.view == 'recipient':
    recipient_view()
elif st.session_state.view == 'hospital':
    hospital_view()

# Footer
st.markdown("---")
st.markdown("<p style='text-align: center; color: #64748b; font-size: 0.8rem;'>Satisfying national medical, ethical, and logistical constraints. © 2026 LifeLink Coordination Network</p>", unsafe_allow_html=True)
