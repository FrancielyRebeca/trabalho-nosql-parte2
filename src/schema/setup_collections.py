from pymongo.errors import CollectionInvalid
from src.config.db import db


def _ensure_collection(name: str, validator: dict | None = None):
    if name in db.list_collection_names():
        if validator:
            db.command({"collMod": name, "validator": validator, "validationLevel": "strict"})
        return db[name]
    kwargs = {}
    if validator:
        kwargs["validator"] = validator
        kwargs["validationLevel"] = "strict"
    try:
        return db.create_collection(name, **kwargs)
    except CollectionInvalid:
        return db[name]


def setup_collections():
    # 1. usuario
    _ensure_collection("usuarios", {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["cpf", "nome"],
            "properties": {
                "cpf": {"bsonType": ["long", "int", "double", "string"]},
                "nome": {"bsonType": "string", "minLength": 1, "maxLength": 100},
                "data_nascimento": {"bsonType": ["string", "date", "null"]},
                "email": {"bsonType": ["array", "null"], "items": {"bsonType": "string"}},
                "telefone": {"bsonType": ["array", "null"], "items": {"bsonType": "string"}},
                "login": {"bsonType": ["string", "null"], "maxLength": 45},
                "senha": {"bsonType": ["string", "null"], "maxLength": 32},
            },
        }
    })
    db.usuarios.create_index("cpf", unique=True)
    db.usuarios.create_index("login", unique=True, sparse=True)

    # 2. departamento
    _ensure_collection("departamentos", {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["cod_depto", "nome"],
            "properties": {
                "cod_depto": {"bsonType": "string", "minLength": 1, "maxLength": 5},
                "nome": {"bsonType": "string", "minLength": 1, "maxLength": 50},
                "chefe": {"bsonType": ["string", "null"], "maxLength": 7},
                "orcamento": {"bsonType": ["double", "int", "long", "null"], "minimum": 0, "exclusiveMinimum": True},
                "comissal": {"bsonType": ["double", "int", "long", "null"]},
            },
        }
    })
    db.departamentos.create_index("cod_depto", unique=True)

    # 3. professor
    _ensure_collection("professores", {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["mat_professor"],
            "properties": {
                "mat_professor": {"bsonType": "string", "minLength": 1, "maxLength": 7},
                "cpf": {"bsonType": ["long", "int", "double", "string", "null"]},
                "departamento": {"bsonType": ["string", "null"], "maxLength": 5},
                "formacao": {
                    "bsonType": ["string", "null"],
                    "enum": ["Graduação", "Especialização", "Mestrado", "Doutorado", None],
                },
                "data_admissao": {"bsonType": ["string", "date", "null"]},
                "tipo_jornada_trabalho": {
                    "bsonType": ["string", "null"],
                    "enum": ["20h", "40h", "DE", None],
                },
                "salario": {"bsonType": ["double", "int", "long", "null"]},
            },
        }
    })
    db.professores.create_index("mat_professor", unique=True)
    db.professores.create_index("cpf", unique=True, sparse=True)

    # 4. curso
    _ensure_collection("cursos", {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["id_curso", "nome", "turno"],
            "properties": {
                "id_curso": {"bsonType": ["int", "long"]},
                "nome": {"bsonType": "string", "minLength": 1, "maxLength": 100},
                "grau": {
                    "bsonType": ["string", "null"],
                    "enum": ["Bacharelado", "Licenciatura Plena", None],
                },
                "turno": {
                    "bsonType": "string",
                    "enum": ["Matutino", "Vespertino", "Noturno", "Turno Indefinido"],
                },
                "campus": {"bsonType": ["string", "null"], "maxLength": 100},
                "nivel": {
                    "bsonType": ["string", "null"],
                    "enum": ["Graduação", "Mestrado", "Doutorado", "Lato", None],
                },
            },
        }
    })
    db.cursos.create_index("id_curso", unique=True)
    db.cursos.create_index([("nome", 1), ("turno", 1), ("campus", 1), ("nivel", 1)], unique=True)

    # 5. estudante
    _ensure_collection("estudantes", {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["mat_estudante"],
            "properties": {
                "mat_estudante": {"bsonType": "string", "minLength": 1, "maxLength": 7},
                "cpf": {"bsonType": ["long", "int", "double", "string", "null"]},
                "mc": {"bsonType": ["double", "int", "long", "null"]},
                "ano_ingresso": {"bsonType": ["int", "long", "null"]},
            },
        }
    })
    db.estudantes.create_index("mat_estudante", unique=True)
    db.estudantes.create_index("cpf", unique=True, sparse=True)

    # 6. vinculo
    _ensure_collection("vinculos", {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["id_vinculo"],
            "properties": {
                "id_vinculo": {"bsonType": ["int", "long"]},
                "mat_estudante": {"bsonType": ["string", "null"], "maxLength": 7},
                "curso": {"bsonType": ["int", "long", "null"]},
                "data_entrada": {"bsonType": ["string", "date", "null"]},
                "status": {
                    "bsonType": ["string", "null"],
                    "enum": ["Ativo", "Cancelada", "Formando", "Graduado", None],
                },
                "data_saida": {"bsonType": ["string", "date", "null"]},
            },
        }
    })
    db.vinculos.create_index("id_vinculo", unique=True)

    # 7. projeto
    _ensure_collection("projetos", {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["id_projeto"],
            "properties": {
                "id_projeto": {"bsonType": ["int", "long"]},
                "descricao": {"bsonType": ["string", "null"]},
            },
        }
    })
    db.projetos.create_index("id_projeto", unique=True)

    # 8. plano
    _ensure_collection("planos", {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["mat_estudante", "ano"],
            "properties": {
                "id_projeto": {"bsonType": ["int", "long", "null"]},
                "mat_professor": {"bsonType": ["string", "null"], "maxLength": 7},
                "mat_estudante": {"bsonType": "string", "minLength": 1, "maxLength": 7},
                "ano": {"bsonType": ["int", "long"]},
            },
        }
    })
    db.planos.create_index([("mat_estudante", 1), ("ano", 1)], unique=True)

    # 9. disciplina
    _ensure_collection("disciplinas", {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["cod_disc", "nome"],
            "properties": {
                "cod_disc": {"bsonType": "string", "minLength": 1, "maxLength": 8},
                "nome": {"bsonType": "string", "minLength": 1, "maxLength": 40},
                "pre_req": {"bsonType": ["string", "null"], "maxLength": 8},
                "creditos": {"bsonType": ["int", "long", "null"], "minimum": 1, "maximum": 11},
                "depto_responsavel": {"bsonType": ["string", "null"], "maxLength": 5},
            },
        }
    })
    db.disciplinas.create_index("cod_disc", unique=True)

    # 10. semestre
    _ensure_collection("semestres", {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["ano", "semestre"],
            "properties": {
                "ano": {"bsonType": ["int", "long"]},
                "semestre": {"bsonType": ["int", "long"]},
                "data_inicio": {"bsonType": ["string", "date", "null"]},
                "data_fom": {"bsonType": ["string", "date", "null"]},
            },
        }
    })
    db.semestres.create_index([("ano", 1), ("semestre", 1)], unique=True)

    # 11. sala
    _ensure_collection("salas", {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["id_sala"],
            "properties": {
                "id_sala": {"bsonType": ["int", "long"]},
                "descricao": {"bsonType": ["string", "null"]},
            },
        }
    })
    db.salas.create_index("id_sala", unique=True)

    # 12. horario
    _ensure_collection("horarios", {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["id_horario", "dia", "slot"],
            "properties": {
                "id_horario": {"bsonType": ["int", "long"]},
                "dia": {"bsonType": "string", "minLength": 1, "maxLength": 15},
                "slot": {"bsonType": ["int", "long"]},
            },
        }
    })
    db.horarios.create_index("id_horario", unique=True)

    # 13. turma
    _ensure_collection("turmas", {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["id_turma", "cod_disc"],
            "properties": {
                "id_turma": {"bsonType": ["int", "long"]},
                "cod_disc": {"bsonType": "string", "minLength": 1, "maxLength": 8},
                "numero": {"bsonType": ["int", "long", "null"]},
                "ano": {"bsonType": ["int", "long", "null"]},
                "semestre": {"bsonType": ["int", "long", "null"]},
            },
        }
    })
    db.turmas.create_index("id_turma", unique=True)
    db.turmas.create_index([("cod_disc", 1), ("numero", 1), ("semestre", 1), ("ano", 1)], unique=True)

    # 14. leciona
    _ensure_collection("leciona", {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["id_turma", "mat_professor"],
            "properties": {
                "id_turma": {"bsonType": ["int", "long"]},
                "mat_professor": {"bsonType": "string", "minLength": 1, "maxLength": 7},
            },
        }
    })
    db.leciona.create_index([("id_turma", 1), ("mat_professor", 1)], unique=True)

    # 15. alocacao
    _ensure_collection("alocacoes", {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["id_turma", "id_horario"],
            "properties": {
                "id_turma": {"bsonType": ["int", "long"]},
                "id_horario": {"bsonType": ["int", "long"]},
                "id_sala": {"bsonType": ["int", "long", "null"]},
            },
        }
    })
    db.alocacoes.create_index([("id_turma", 1), ("id_horario", 1)], unique=True)
    db.alocacoes.create_index([("id_horario", 1), ("id_sala", 1)], unique=True, sparse=True)

    # 16. cursa
    _ensure_collection("cursa", {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["mat_estudante", "id_turma"],
            "properties": {
                "mat_estudante": {"bsonType": "string", "minLength": 1, "maxLength": 7},
                "id_turma": {"bsonType": ["int", "long"]},
                "nota": {"bsonType": ["double", "int", "long", "null"]},
            },
        }
    })
    db.cursa.create_index([("mat_estudante", 1), ("id_turma", 1)], unique=True)

    print("Todas as 16 coleções, validações ($jsonSchema) e índices foram configurados.")


if __name__ == "__main__":
    setup_collections()
