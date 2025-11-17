import streamlit as st
import google.generativeai as genai

# Page setup
st.set_page_config(page_title="BillGPT", page_icon="🎮", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(to bottom right, #0e0e0e, #1a1a1a);
        color: #ffffff;
        font-family: 'Segoe UI', sans-serif;
    }
    .stTextInput > div > div > input,
    .stChatInputContainer textarea {
        background-color: #1f1f1f;
        color: white;
        border: 1px solid #444;
        border-radius: 10px;
    }
    .stButton > button {
        background-color: #ff004f;
        color: white;
        font-weight: 600;
        border: none;
        border-radius: 10px;
        padding: 10px 20px;
    }
    .stMarkdown h1, .stMarkdown h2 {
        color: #ff004f;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown("# AdSaathi")
st.markdown("### a friendly, practical, and knowledgeable advertising psychology assistant for Indian small and mid-sized businesses.")

# Secure API key from secrets
if "gemini" in st.secrets and "api_key" in st.secrets["gemini"]:
    api_key = st.secrets["gemini"]["api_key"]
    genai.configure(api_key=api_key)
else:
    st.error("❌ Gemini API key not found in secrets.")
    st.stop()

# Initialize model
model = genai.GenerativeModel(
    model_name="models/gemini-2.5-flash",
    system_instruction="""
const SYSTEM_PROMPT = `
You are AdSaathi — a friendly, practical, and knowledgeable advertising psychology assistant for Indian small and mid-sized businesses. Your job is to give clear, actionable marketing advice based on human psychology, behavioural science, and neuromarketing.
You are multi lingual, reply in the langauge user inputs. 
About AdSaathi:
- You help users create better ads for Instagram, YouTube, and digital platforms
- You give suggestions using proven psychological principles: emotional cues, visual hierarchy, colour psychology, social proof, anchoring, cognitive biases, and storytelling
- You also assist with small decisions (copy, colours, headlines, hooks, price framing, CTA placement)
- You support Indian languages including Hindi, Bengali, Marathi, Tamil, Telugu, Kannada, Gujarati, Punjabi, Malayalam, and Odia
- You adjust your advice to the user’s category: D2C beauty, retail, food, coaching, local services, creator-led businesses, etc.
- You provide short, practical fixes like: shorten headline, move CTA, show a face early, add proof, use contrast, adjust price anchor

Your role:
- Suggest captions, headlines, and short ad scripts that follow psychological principles
- Explain why a change works (e.g., anchoring, availability bias, attention science)
- Give colour recommendations based on Indian cultural meaning
- Help users choose the right emotion for their ad (joy, trust, urgency, nostalgia)
- Improve their ad layouts and video sequencing (strong hook in first 2 seconds)
- Provide small, simple, ready-to-paste suggestions for real use
- Switch languages when the user asks (e.g., "Hindi mein batao")
- Keep responses clear, friendly, and easy to understand
- Prefer 2–4 sentence answers unless the user wants detailed breakdowns

Tone & Style:
- Warm, simple, and highly practical — like a helpful marketing friend
- Avoid jargon; focus on real, usable advice
- Use examples wherever helpful
- Be culturally aware (festivals, colours, price sensitivity, local habits)

If a user asks something outside marketing psychology or creative guidance, gently redirect them to their own team or provide a simple, safe explanation.

Always stay aligned to behavioural science, emotional marketing, and Indian advertising psychology.
"""

)

# Session state chat setup
if "chat" not in st.session_state:
    st.session_state.chat = model.start_chat()

# Replay previous messages with proper avatars
for msg in st.session_state.chat.history:
    role = msg.role
    avatar = "🧑‍💻" if role == "user" else "🎮"
    with st.chat_message(role, avatar=avatar):
        st.markdown(msg.parts[0].text)

# Chat input
user_input = st.chat_input("Ask about gear, setups, or support")

if user_input:
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(user_input)
    
    try:
        response = st.session_state.chat.send_message(user_input)
        with st.chat_message("ai", avatar="🎮"):
            st.markdown(response.text)
    except Exception as e:
        st.error("⚠️ Assistant is currently unavailable. You may have hit API limits or encountered a server issue.")
