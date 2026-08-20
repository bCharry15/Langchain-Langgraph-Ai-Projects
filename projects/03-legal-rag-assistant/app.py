import streamlit as st

from rag_system import query_rag, get_retriever_info
from config import EMBEDDING_MODE, QUERY_MODEL, GENERATION_MODEL


# Configuración de la página
st.set_page_config(
    page_title="Sistema RAG - Asistente Legal",
    page_icon="⚖️",
    layout="wide"
)


# Título
st.title("⚖️ Sistema RAG - Asistente Legal")
st.divider()


# Inicializar historial de chat
if "messages" not in st.session_state:
    st.session_state.messages = []


# Sidebar
with st.sidebar:

    st.header("📋 Información del Sistema")

    # Información del retriever
    retriever_info = get_retriever_info()

    st.markdown("**🔍 Retriever:**")
    st.info(
        f"Tipo: {retriever_info['tipo']}"
    )

    # Información de modelos
    st.markdown("**🤖 Modelos:**")

    st.info(
        f"🔎 Embeddings: {EMBEDDING_MODE}\n\n"
        f"💬 Consultas: {QUERY_MODEL}\n\n"
        f"🧠 Respuestas: {GENERATION_MODEL}"
    )

    st.divider()

    if st.button(
        "🗑️ Limpiar Chat",
        type="secondary",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.rerun()


# Layout principal
col1, col2 = st.columns([2, 1])


# Chat
with col1:

    st.markdown("### 💬 Chat")

    # Mostrar historial
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])


# Documentos relevantes
with col2:

    st.markdown("### 📄 Documentos Relevantes")

    if st.session_state.messages:

        last_message = st.session_state.messages[-1]

        if (
            last_message["role"] == "assistant"
            and "docs" in last_message
        ):

            docs = last_message["docs"]

            if docs:

                for doc in docs:

                    with st.expander(
                        f"📄 Fragmento {doc['fragmento']}",
                        expanded=False
                    ):

                        st.markdown(
                            f"**Fuente:** {doc['fuente']}"
                        )

                        st.markdown(
                            f"**Página:** {doc['pagina']}"
                        )

                        st.markdown(
                            "**Contenido:**"
                        )

                        st.text(
                            doc["contenido"]
                        )


# Input del usuario
if prompt := st.chat_input(
    "Escribe tu consulta sobre contratos de arrendamiento..."
):

    # Guardar mensaje del usuario
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # Generar respuesta
    with st.spinner("🔍 Analizando..."):

        response, docs = query_rag(prompt)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response,
                "docs": docs
            }
        )

    st.rerun()


# Footer
st.divider()

st.markdown(
    """
    <div style='text-align: center; color: #666;'>
        🏛️ Asistente Legal con MMR Retriever
    </div>
    """,
    unsafe_allow_html=True
)