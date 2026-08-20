from langchain_chroma import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_classic.retrievers.multi_query import MultiQueryRetriever
from langchain.retrievers import EnsambleRetriever
import streamlit as st

from config import *
from prompts import *


@st.cache_resource
def initialize_rag_system():

    # Vectorstore initialization
    vectorstore = Chroma(
        embedding_function=GoogleGenerativeAIEmbeddings(
            model=EMBEDDING_MODE
        ),
        persist_directory=VECTORSTORE_PATH
    )

    # Modelos
    llm_queries = ChatGoogleGenerativeAI(
        model=QUERY_MODEL,
        temperature=0
    )

    llm_generation = ChatGoogleGenerativeAI(
        model=GENERATION_MODEL,
        temperature=0
    )

    # Retriever MMR (Maximal Marginal Relevance)
    base_retriever = vectorstore.as_retriever(
        search_type=SEARCH_TYPE,
        search_kwargs={
            "k": SEARCH_K,
            "lambda_mult": MMR_DIVERSITY_LAMBDA,
            "fetch_k": MMR_FETCH_K
        }
    )

    # Ret 

    # Prompt personalizado para MultiQueryRetriever
    multi_query_prompt = PromptTemplate.from_template(
        MULTI_QUERY_PROMPT
    )

    # MultiQueryRetriever
    mmr_multi_retriever = MultiQueryRetriever.from_llm(
        retriever=base_retriever,
        llm=llm_queries,
        prompt=multi_query_prompt
    )

    # Prompt principal RAG
    prompt = PromptTemplate.from_template(RAG_TEMPLATE)

    # Formatear documentos recuperados
    def format_docs(docs):
        formatted = []

        for i, doc in enumerate(docs):
            header = f"[Fragmento {i}]"

            if doc.metadata:

                if "source" in doc.metadata:
                    source = doc.metadata["source"]

                    if "\\" in source:
                        source = source.split("\\")[-1]

                    header += f" - Fuente: {source}"

                if "page" in doc.metadata:
                    header += f" - Página: {doc.metadata['page']}"

            content = doc.page_content.strip()

            formatted.append(
                f"{header}\n{content}"
            )

        return "\n\n".join(formatted)

    # Cadena RAG
    rag_chain = (
        {
            "context": mmr_multi_retriever | format_docs,
            "question": RunnablePassthrough()
        }
        | prompt
        | llm_generation
        | StrOutputParser()
    )

    return rag_chain, mmr_multi_retriever


def query_rag(question):

    try:

        rag_chain, retriever = initialize_rag_system()

        # Obtener respuesta
        response = rag_chain.invoke(question)

        # Obtener documentos relevantes
        docs = retriever.invoke(question)

        # Formatear documentos relevantes
        docs_info = []

        for i, doc in enumerate(docs[:SEARCH_K]):

            doc_info = {
                "fragmento": i,
                "contenido": (
                    doc.page_content[:1000] + "..."
                    if len(doc.page_content) > 1000
                    else doc.page_content
                ),
                "fuente": (
                    doc.metadata
                    .get("source", "Desconocida")
                    .split("\\")[-1]
                ),
                "pagina": doc.metadata.get(
                    "page",
                    "Desconocida"
                )
            }

            docs_info.append(doc_info)

        return response, docs_info

    except Exception as e:

        error_msg = (
            f"Error al procesar la consulta: {str(e)}"
        )

        return error_msg, []


def get_retriever_info():

    return {
        "tipo": SEARCH_TYPE.upper(),
        "documentos": SEARCH_K,
        "diversidad": MMR_DIVERSITY_LAMBDA,
        "candidatos": MMR_FETCH_K,
        "umbral": None
    }