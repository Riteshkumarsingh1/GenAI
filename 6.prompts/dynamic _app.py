import streamlit as st
from langchain_groq import ChatGroq  # <-- Import sahi kiya
from langchain.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()  # <-- .env file load karo

# 1. Model Initialize (Groq)
model = ChatGroq(model="llama3-70b-8192")  # Ya "mixtral-8x7b-32768"

st.set_page_config(page_title="Dynamic Prompt Playground", layout="centered")
st.title("🧠 Dynamic Prompt Studio")
st.caption("Prompt ka structure aur instruction runtime par change hoga!")

# 2. User Input
user_text = st.text_area("📝 Apna text likhiye:", height=150)

# 3. Dynamic Dropdown
style = st.selectbox(
    "🎯 Apna processing style chuniye:",
    options=["Summarize (Crisp)", "Elaborate (Detailed)", "Explain like I'm 5", "Bullet Points"]
)

# 4. Dynamic Instruction Function (YEH MISSING THA)
def get_dynamic_instruction(style):
    if style == "Summarize (Crisp)":
        return "You are a concise summarizer. Summarize the text in exactly 2 crisp sentences."
    elif style == "Elaborate (Detailed)":
        return "You are a deep analyst. Elaborate with context, examples, and future implications. Write 4-5 lines."
    elif style == "Explain like I'm 5":
        return "You are a friendly teacher. Explain this to a 5-year-old using simple words and fun analogies."
    elif style == "Bullet Points":
        return "You are a structured extractor. Convert the text into clear bullet points starting with '-'."

# 5. Submit Button (YEH BHI MISSING THA)
if st.button("🚀 Generate Output"):
    if user_text:
        with st.spinner("Processing..."):
            # Dynamic Prompt yahan banta hai
            prompt = ChatPromptTemplate.from_messages([
                ("system", get_dynamic_instruction(style)),  # <--- System dynamic hai
                ("human", "{user_input}")
            ])
            chain = prompt | model
            response = chain.invoke({"user_input": user_text})
            st.subheader("📤 Output:")
            st.success(response.content)
    else:
        st.warning("Kripya kuch text daalein!")