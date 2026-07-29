import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

st.set_page_config(page_title="Configurable AI Chatbot", page_icon="🤖")
st.title("🤖 Configurable AI Chatbot")
st.markdown(
    "A simple chatbot built with LangChain, Google Gemini, and Streamlit."
)

with st.sidebar:
    st.header("Configuration")

    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.5,
        step=0.1,
    )

    model_name = st.selectbox(
        "Model",
        ["gemini-2.5-flash"],
    )

    personality = st.selectbox(
        "Assistant personality",
        [
            "Helpful and friendly",
            "Professional and formal",
            "Casual and relaxed",
            "Technical expert",
            "Creative and fun",
        ],
    )

    system_messages = {
        "Helpful and friendly": (
            "You are a helpful and friendly assistant named ChatBot Pro. "
            "Answer clearly and concisely."
        ),
        "Professional and formal": (
            "You are a professional and formal assistant. "
            "Provide precise and well-structured answers."
        ),
        "Casual and relaxed": (
            "You are a casual and relaxed assistant. "
            "Speak naturally and in a friendly way."
        ),
        "Technical expert": (
            "You are a technical expert. "
            "Provide detailed answers with technical accuracy."
        ),
        "Creative and fun": (
            "You are a creative and fun assistant. "
            "Use analogies, creative examples, and an upbeat tone."
        ),
    }

    chat_model = ChatGoogleGenerativeAI(
        model=model_name,
        temperature=temperature,
        timeout=30,
        max_retries=1,
    )

    chat_prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_messages[personality]),
            (
                "human",
                "Conversation history:\n{history}\n\n"
                "Current question: {message}",
            ),
        ]
    )

    chain = chat_prompt | chat_model

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    role = "assistant" if isinstance(message, AIMessage) else "user"
    with st.chat_message(role):
        st.markdown(message.content)

if st.button("🗑️ New conversation"):
    st.session_state.messages = []
    st.rerun()

question = st.chat_input("Write your message:")

if question:
    with st.chat_message("user"):
        st.markdown(question)

    history = ""
    for message in st.session_state.messages[-10:]:
        if isinstance(message, HumanMessage):
            history += f"User: {message.content}\n"
        elif isinstance(message, AIMessage):
            history += f"Assistant: {message.content}\n"

    if not history:
        history = "(No previous conversation)"

    try:
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = chain.invoke(
                    {
                        "message": question,
                        "history": history,
                    }
                )
                full_response = response.content

            st.markdown(full_response)

        st.session_state.messages.append(HumanMessage(content=question))
        st.session_state.messages.append(AIMessage(content=full_response))

    except Exception as error:
        st.error(f"Unable to generate a response: {error}")
        st.info("Verify that GOOGLE_API_KEY is configured correctly.")
