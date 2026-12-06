"""API REST de uma aplicação de TODO list (Exercício 4.1).

Contrato: tutorial_4.1.md, seção 3. Armazenamento em memória — zera ao
reiniciar o processo, de propósito (o autograder conta com store vazio).
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="API de Tarefas (TODO list)", version="1.0.0")

# Store em memória. Zera quando o processo reinicia.
_tarefas: dict[int, dict] = {}
_proximo_id = 1


class TarefaIn(BaseModel):
    titulo: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/tarefas", status_code=201)
def criar(tarefa: TarefaIn):
    global _proximo_id
    nova = {"id": _proximo_id, "titulo": tarefa.titulo, "concluida": False}
    _tarefas[_proximo_id] = nova
    _proximo_id += 1
    return nova
