import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# ------------------------
# 1️⃣ Load API Key from .env
# ------------------------
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("❌ GEMINI_API_KEY not found. Please add it to your .env file.")
    st.stop()

genai.configure(api_key=api_key)

# ------------------------
# 2️⃣ Streamlit App Config
# ------------------------
st.set_page_config(page_title="GBD Multi-Tool AI", layout="wide")
st.title("🤖 GBD - Multi-Functional AI Assistant")

# Sidebar Menu
menu = st.sidebar.selectbox(
    "Choose a section",
    ["Home", "AI Chatbot", "Art Shop", "Courier Tracker", "Affiliate Links", "Contact"],
    key="main_menu"
)

# --- HOME ---
if menu == "Home":
    st.subheader("🏠 Welcome to GBD")
    st.write("A multi-functional AI platform built with Streamlit and Gemini AI.")
    st.write("Use the sidebar to explore tools — chat with AI, generate art, track parcels, and more!")

# --- AI CHATBOT ---
elif menu == "AI Chatbot":
    st.subheader("💬 GBD Chatbot")
    user_input = st.text_input("Ask GBD anything:", key="chat_input")
    
    if st.button("Send", key="chat_send") and user_input:
        try:
            # Fetch available models
            all_models = genai.list_models()
            # Filter models that support generate_content
            valid_models = [
                m for m in all_models if "generateContent" in getattr(m, "supported_methods", [])
            ]
            
            if not valid_models:
                st.error("❌ No compatible models found for generate_content.")
            else:
                model_name = valid_models[0].name  # pick first compatible model
                model = genai.GenerativeModel(model_name)
                
                # Generate response
                response = model.generate_content(user_input)
                st.success(response.text)
        except Exception as e:
            st.error(f"❌ Error generating response: {e}")

# --- ART SHOP ---
elif menu == "Art Shop":
    st.subheader("🎨 AI Art Generator & Shop")
    art_idea = st.text_input("Describe your art idea:", key="art_idea")
    if st.button("Generate Art", key="generate_art") and art_idea:
        st.info("Art generation is coming soon! Stay tuned.")

# --- COURIER TRACKER ---
elif menu == "Courier Tracker":
    st.subheader("📦 Courier Tracker")
    tracking_number = st.text_input("Enter tracking number:", key="tracking_input")
    carrier = st.selectbox("Choose your courier:", ["DHL", "FedEx", "J&T", "PosLaju"], key="carrier_select")
    if st.button("Track Package", key="track_btn") and tracking_number:
        st.info(f"Tracking {tracking_number} via {carrier} is coming soon!")

# --- AFFILIATE LINKS ---
elif menu == "Affiliate Links":
    st.subheader("🛍️ Affiliate Deals")
    st.write("Support us by checking out these links!")
    st.markdown("[🟣 Temu Deals](https://temu.com)")
    st.markdown("[🟢 Shopee Offers](https://shopee.com)")

# --- CONTACT ---
elif menu == "Contact":
    st.subheader("📞 Contact Us")
    st.write("Built by a young developer 💡 | Email: contact@gbd.ai (placeholder)")




    