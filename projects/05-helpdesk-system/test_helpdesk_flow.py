import sqlite3
import unittest
from types import SimpleNamespace
from unittest.mock import Mock

from langchain_core.documents import Document
from langgraph.checkpoint.sqlite import SqliteSaver

from graph import HelpdeskGraph
from rag_system import VectorRAGSystem


class HelpdeskFlowTests(unittest.TestCase):
    def make_rag(self, documents=None):
        rag = VectorRAGSystem.__new__(VectorRAGSystem)
        rag.retriever = Mock()
        rag.retriever.invoke.return_value = documents or []
        rag._generar_respuesta = Mock(return_value="Reinicia la aplicación.")
        return rag

    def test_context_is_returned_in_every_search_outcome(self):
        document = Document(page_content="Error 500: reinicia la aplicación.",
                            metadata={"filename": "soporte.txt"})
        for outcome in ("unavailable", "empty", "blank", "success", "error"):
            with self.subTest(outcome=outcome):
                rag = self.make_rag([document])
                if outcome == "unavailable":
                    rag.retriever = None
                elif outcome == "empty":
                    rag.retriever.invoke.return_value = []
                elif outcome == "blank":
                    rag.retriever.invoke.return_value = [Document(page_content=" ")]
                elif outcome == "error":
                    rag.retriever.invoke.side_effect = RuntimeError("Fallo simulado")
                result = rag.buscar("Error 500 en la aplicación")
                self.assertIsInstance(result["contexto"], str)
                if outcome == "success":
                    self.assertIn(document.page_content, result["contexto"])
                    self.assertEqual(result["fuentes"], ["soporte.txt"])
                else:
                    self.assertEqual(result["contexto"], "")

    def make_graph(self, classification, documents):
        helpdesk = HelpdeskGraph.__new__(HelpdeskGraph)
        helpdesk.rag = self.make_rag(documents)
        helpdesk.llm = Mock()
        helpdesk.llm.invoke.return_value = SimpleNamespace(content=classification)
        conn = sqlite3.connect(":memory:", check_same_thread=False)
        self.addCleanup(conn.close)
        compiled = helpdesk.crear_grafo().compile(
            checkpointer=SqliteSaver(conn), interrupt_before=["procesar_humano"]
        )
        return helpdesk, compiled

    def test_automatic_ticket(self):
        document = Document(page_content="Error 500: reinicia la aplicación.")
        helpdesk, graph = self.make_graph("automatico", [document])
        result = graph.invoke(
            {"consulta": "Error 500", "historial": []},
            config={"configurable": {"thread_id": "automatico"}},
        )
        self.assertIn("Reinicia la aplicación.", result["respuesta_final"])
        self.assertIn(document.page_content, result["contexto_rag"])
        self.assertIn(document.page_content, helpdesk.llm.invoke.call_args.args[0])

    def test_escalated_ticket_and_human_resume(self):
        for documents in ([], [Document(page_content="Error 500")]):
            with self.subTest(documents=bool(documents)):
                _, graph = self.make_graph("escalado", documents)
                config = {"configurable": {"thread_id": "humano"}}
                graph.invoke({"consulta": "Error 500", "historial": []}, config)
                self.assertTrue(graph.get_state(config).values["requiere_humano"])
                self.assertFalse(graph.get_state(config).values.get("respuesta_final"))
                # Mismo contrato que app.py al enviar la respuesta del agente.
                graph.update_state(config, {"respuesta_humano": "Servicio reparado."})
                list(graph.stream(None, config=config, stream_mode="updates"))
                state = graph.get_state(config)
                self.assertEqual(state.values["respuesta_final"], "Servicio reparado.")
                self.assertEqual(state.next, ())


if __name__ == "__main__":
    unittest.main()
