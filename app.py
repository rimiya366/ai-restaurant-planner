import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough

# Modern, dark-mode restaurant vibe styling
st.set_page_config(
    page_title="GourmetStudio AI",
    page_icon="🍽️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Injection of custom CSS for typography, premium colors, and glassmorphism cards
st.markdown("""
    <style>
    /* Global Background and Fonts */
    .stApp {
        background: radial-gradient(circle at top right, #1a1a24, #0f0f12);
        color: #f3f4f6;
    }
    
    /* Input Box styling */
    div[data-baseweb="input"] {
        background-color: #1a1a24 !important;
        border: 1px solid #3f3f46 !important;
        border-radius: 8px !important;
    }
    div[data-baseweb="input"] input {
        color: #ffffff !important;
    }
    
    /* Primary Action Button */
    .stButton>button {
        background: linear-gradient(135deg, #e11d48, #be123c) !important;
        color: white !important;
        border: none !important;
        padding: 12px 24px !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 12px rgba(225, 29, 72, 0.3) !important;
    }
    .stButton>button:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 6px 20px rgba(225, 29, 72, 0.5) !important;
    }
    
    /* Styled Containers */
    .brand-card {
        background: rgba(30, 30, 40, 0.65);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 12px;
        padding: 24px;
        margin-top: 20px;
        backdrop-filter: blur(8px);
    }
    .menu-item-row {
        background: rgba(255, 255, 255, 0.03);
        border-left: 3px solid #e11d48;
        padding: 12px 16px;
        margin: 8px 0;
        border-radius: 0 8px 8px 0;
        font-size: 1.05rem;
    }
    </style>
""", unsafe_allow_html=True)

# Cache model configuration
@st.cache_resource
def load_llm():
    return ChatOllama(model="qwen2.5:1.5b", temperature=0.75)

llm = load_llm()

def generate_restaurant_name_and_items(cuisine: str) -> dict:
    prompt_template_name = PromptTemplate.from_template(
        "I want to open a restaurant for {cuisine} food. Suggest a fancy, short name for this. Return ONLY the name."
    )
    prompt_template_items = PromptTemplate.from_template(
        "Suggest exactly 5 elegant signature menu items for a restaurant named {restaurant_name}. Return them ONLY as a comma-separated string."
    )

    chain_1 = {"cuisine": RunnablePassthrough()} | prompt_template_name | llm
    chain_2 = {"restaurant_name": chain_1} | prompt_template_items | llm

    name_output = chain_1.invoke(cuisine).content
    items_output = chain_2.invoke(cuisine).content

    return {
        "restaurant_name": name_output.strip().replace('"', ''),
        "menu_items": [item.strip() for item in items_output.split(",")]
    }

# --- Premium Layout UI ---
st.write("")
st.markdown("<h1 style='text-align: center; font-weight: 800; letter-spacing: -0.5px; color: #ffffff;'>🍽️ GourmetStudio <span style='color: #e11d48;'>AI</span></h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #a1a1aa; margin-bottom: 2rem;'>Architecting high-end open-source culinary concepts locally</p>", unsafe_allow_html=True)

# Dynamic text entry card
with st.container():
    cuisine_input = st.text_input(
        label="Cuisine Input Selector",
        placeholder="Enter a cuisine (e.g., Arabic, Neo-Nordic, Italian, Japanese)...",
        label_visibility="collapsed"
    )
    
    submit_clicked = st.button("Develop Culinary Concept", use_container_width=True)

# Execution Logic
if submit_clicked and cuisine_input:
    with st.spinner("🧑‍🍳 Head chef LLM is composing your menu..."):
        try:
            data = generate_restaurant_name_and_items(cuisine_input)
            
            # Brand Display block
            st.markdown(f"""
                <div class="brand-card">
                    <span style="color: #e11d48; text-transform: uppercase; font-size: 0.75rem; font-weight: 700; letter-spacing: 1.5px;">Brand Identity</span>
                    <h2 style="margin: 8px 0 0 0; color: #ffffff; font-size: 2.2rem; font-weight: 700;">{data['restaurant_name']}</h2>
                    <p style="color: #a1a1aa; margin: 4px 0 0 0; font-style: italic;">Premium {cuisine_input.title()} Gastronomy</p>
                </div>
            """, unsafe_allow_html=True)
            
            # Menu Presentation block
            st.write("")
            st.markdown("<h4 style='font-weight: 600; color: #ffffff;'>📋 Curated Signature Menu</h4>", unsafe_allow_html=True)
            
            for index, item in enumerate(data['menu_items'], 1):
                st.markdown(f"""
                    <div class="menu-item-row">
                        <span style="color: #e11d48; font-weight: 700; margin-right: 8px;">0{index}.</span> {item}
                    </div>
                """, unsafe_allow_html=True)
                
        except Exception as e:
            st.error(f"Verify that Ollama application is active in your system tray. Error diagnostics: {str(e)}")
            
elif submit_clicked and not cuisine_input:
    st.toast("Please specify a cuisine type first!", icon="⚠️")