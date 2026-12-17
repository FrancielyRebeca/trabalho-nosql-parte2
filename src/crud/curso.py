from src.config.db import db


def _proximo_id_curso() -> int:
    ultimo = db.cursos.find_one(sort=[("id_curso", -1)])
    return (ultimo["id_curso"] + 1) if ultimo else 1


def inserir_curso(doc: dict):
    if "id_curso" not in doc or doc["id_curso"] is None:
        doc["id_curso"] = _proximo_id_curso()
    res = db.cursos.insert_one(doc)
    return doc["id_curso"]


def buscar_cursos(filtro: dict | None = None):
    return list(db.cursos.find(filtro or {}, {"_id": 0}))


def atualizar_curso(id_curso: int, novos_dados: dict):
    novos_dados.pop("id_curso", None)
    return db.cursos.update_one({"id_curso": id_curso}, {"$set": novos_dados}).modified_count


def deletar_curso(id_curso: int):
    if db.vinculos.find_one({"curso": id_curso}):
        raise ValueError(f"Integridade referencial: curso {id_curso} está referenciado em vínculos.")
    return db.cursos.delete_one({"id_curso": id_curso}).deleted_count
