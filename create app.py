import streamlit as st
from assistant import NovaAssistant
from game_creator import GameCreator
from model_creator import ModelCreator
from coding_assistant import CodingAssistant

st.set_page_config(
    page_title="Nova AI",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Nova AI")
st.caption("Your personal AI development assistant")

st.sidebar.title("Nova Tools")

tool = st.sidebar.radio(
    "Choose a tool",
    [
        "AI Chat",
        "Game Creator",
        "AI Model Creator",
        "Coding Assistant"
    ]
)

prompt = st.text_area(
    "What would you like Nova to help you with?"
)

if st.button("Generate"):

    if not prompt.strip():
        st.warning("Please enter an idea first.")

    else:
        try:
            with st.spinner("Nova is thinking..."):

                if tool == "AI Chat":
                    nova = NovaAssistant()
                    result = nova.chat(prompt)

                elif tool == "Game Creator":
                    nova = GameCreator()
                    result = nova.create_game(prompt)

                elif tool == "AI Model Creator":
                    nova = ModelCreator()
                    result = nova.create_model(prompt)

                else:
                    nova = CodingAssistant()
                    result = nova.help_with_code(prompt)

            st.subheader("Nova's Response")
            st.markdown(result)

        except Exception as error:
            st.error(f"Something went wrong: {error}")
