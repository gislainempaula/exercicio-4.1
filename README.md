# Exercício 4.1 — API REST de uma aplicação de TODO list (POST/GET/PUT)

**Aluna:** Gislaine Martins de Paula
**Disciplina:** IDP-TD 2026
**Framework usado:** FastAPI + Uvicorn

---

## O que esta API faz

API REST que serve de **backend de uma aplicação de TODO list**. Ela gerencia **tarefas** (`{id, titulo, concluida}`) com armazenamento em memória e roda em `http://localhost:8000`. Implementa POST (criar), GET (ler) e PUT (atualizar), seguindo o contrato do [tutorial_4.1.md](https://github.com/alexlopespereira/idp_governodigital/blob/main/exercicios/tutorial_4.1.md).

## Estrutura

- [app/main.py](app/main.py) — implementação da API
- [requirements.txt](requirements.txt) — dependências (`fastapi`, `uvicorn`)
- [`.autograde-exercise`](.autograde-exercise) — marcador do autograder (conteúdo: `4.1`)

## Como rodar

```bash
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

## Como validar

Com a API rodando (recém-reiniciada, store vazio), em outro terminal dentro do repo:

```bash
autograde validar 4.1
```

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| GET | `/health` | liveness — `{"status":"ok"}` |
| POST | `/tarefas` | cria tarefa a partir de `{"titulo": "..."}` |
| GET | `/tarefas/{id}` | lê uma tarefa (404 se não existe) |
| GET | `/tarefas` | lista todas |
| PUT | `/tarefas/{id}` | atualiza `titulo` e `concluida` |

## Decisões de implementação

- **Framework:** FastAPI. Valida o corpo das requisições com Pydantic e devolve `422` automaticamente quando faltam campos ou os tipos estão errados (por exemplo, `concluida` como string), o que protege o contrato.
- **Store:** um `dict[int, dict]` em memória mais um contador `_proximo_id` que começa em `1`. Reiniciar o processo zera os dois, como o autograder espera.
- **404:** uma função auxiliar `_buscar_ou_404` centraliza a busca e lança `HTTPException(404)` quando o `id` não existe. Assim o GET e o PUT usam a mesma regra.
- **PUT:** substitui `titulo` e `concluida` (os dois obrigatórios, como manda o contrato) e devolve a tarefa atualizada. O `id` nunca muda.
