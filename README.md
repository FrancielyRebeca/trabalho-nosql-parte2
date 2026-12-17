# Trabalho Prático de Engenharia de Dados — Parte 2 (NoSQL / MongoDB)

Este projeto implementa o mapeamento do esquema relacional `universidade` (PostgreSQL) para **MongoDB** hospedado na **AWS** (via MongoDB Atlas, região `us-east-1`), garantindo restrições de chave, domínio, `NOT NULL` e integridade referencial, além das operações de **CRUD** para `usuario`, `estudante`, `vinculo` e `curso`.

## Estrutura do Projeto

```text
trabalho-nosql-parte2/
├── docs/
│   ├── pesquisa-e-mapeamento.md     # Estudo NoSQL, métodos de mapeamento e restrições
│   ├── mapeamento-esquema.md        # Mapeamento das 16 tabelas do script universidade
│   └── evidencias-crud/             # Prints e saídas comprovando o efeito do CRUD no banco
├── src/
│   ├── config/
│   │   └── db.py                    # Conexão com o MongoDB (lendo do .env)
│   ├── schema/
│   │   └── setup_collections.py     # Criação das 16 coleções, $jsonSchema e índices únicos
│   ├── seed/
│   │   └── import_data.py           # Carga inicial dos dados do script universidade
│   ├── crud/
│   │   ├── usuario_crud.py          # CRUD de usuários
│   │   ├── estudante_crud.py        # CRUD de estudantes
│   │   ├── vinculo_crud.py          # CRUD de vínculos
│   │   └── curso_crud.py            # CRUD de cursos
│   └── main.py                      # Demonstração completa do CRUD (INSERT, READ, UPDATE, DELETE)
├── .env                             # Credenciais locais (não versionado)
├── .gitignore                       # Arquivos ignorados pelo Git
└── README.md
```
## Pré-requisitos

* Python 3.10+
* Cluster MongoDB hospedado na AWS (com IP liberado no acesso à rede)

## Como Configurar e Executar

1. **Instale as dependências:**
   ```bash
   pip install pymongo python-dotenv
2.**Configure o arquivo .env na raiz do projeto:**
    ```env
    MONGODB_URI=mongodb+srv://SEU_USUARIO:SUA_SENHA@cluster-universidade.xxxxx.mongodb net/?retryWrites=true&w=majority
    MONGODB_DB=universidade_nosql
3.**Teste a conexão com o MongoDB:**
    ```Bash
    python src/config/db.py
4.**Crie as 16 coleções com validações ($jsonSchema) e índices únicos:**
    ```Bash
    python -m src.schema.setup_collections
5.**Carregue os dados iniciais do script universidade:**
    ```Bash
    python -m src.seed.import_data
6.**Execute a demonstração do CRUD (usuario, curso, estudante e vinculo):**
    ```Bash
    python -m src.main

---

### Dica rápida antes de subir para o GitHub
Rode `git status` no terminal do VSCode e confirme que o arquivo **`.env` não aparece** na lista de arquivos para commit — se não aparecer, seu `.gitignore` está funcionando corretamente!
