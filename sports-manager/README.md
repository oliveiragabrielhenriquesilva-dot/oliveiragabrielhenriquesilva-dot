# Sports Manager — laboratório de aprendizagem

Exemplo inicial criado com apoio de IA para estudar Python, SQLite, FastAPI e testes. Não representa domínio independente nem código de produção. Todos os dados devem ser fictícios.

## Executar
```sh
cd sports-manager
python -m venv .venv
pip install -r requirements.txt
python -m uvicorn app:app --reload
python -m pytest -q
```
Ative o ambiente virtual antes de instalar dependências. Abra http://127.0.0.1:8000/docs.

## Exercícios
1. Explique cada função e escreva uma consulta SQL sem copiar.
2. Adicione cadastro de jogadores com vínculo à equipe.
3. Implemente resultados de partidas e classificação, com testes.
4. Documente as decisões e faça commits próprios.

A versão inicial implementa somente equipes. Não contém autenticação; utilize apenas localmente. O banco é temporário em memória.
