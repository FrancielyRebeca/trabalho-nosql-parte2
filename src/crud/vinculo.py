from src.config.db import db


def _proximo_id_vinculo() -> int:
    ultimo = db.vinculos.find_one(sort=[("id_vinculo", -1)])
    return (ultimo["id_vinculo"] + 1) if ultimo else 1


def inserir_vinculo(doc: dict):
    if "id_vinculo" not in doc or doc["id_vinculo"] is None:
        doc["id_vinculo"] = _proximo_id_vinculo()
    if doc.get("mat_estudante") and not db.estudantes.find_one({"mat_estudante": doc["mat_estudante"]}):
        raise ValueError(f"Integridade referencial: estudante {doc['mat_estudante']} não existe.")
    if doc.get("curso") is not None and not db.cursos.find_one({"id_curso": doc["curso"]}):
        raise ValueError(f"Integridade referencial: curso {doc['curso']} não existe.")
    db.vinculos.insert_one(doc)
    return doc["id_vinculo"]


def buscar_vinculos(filtro: dict | None = None):
    return list(db.vinculos.find(filtro or {}, {"_id": 0}))


def atualizar_vinculo(id_vinculo: int, novos_dados: dict):
    novos_dados.pop("id_vinculo", None)
    if "mat_estudante" in novos_dados and novos_dados["mat_estudante"]:
        if not db.estudantes.find_one({"mat_estudante": novos_dados["mat_estudante"]}):
            raise ValueError(f"Integridade referencial: estudante {novos_dados['mat_estudante']} não existe.")
    if "curso" in novos_dados and novos_dados["curso"] is not None:
        if not db.cursos.find_one({"id_curso": novos_dados["curso"]}):
            raise ValueError(f"Integridade referencial: curso {novos_dados['curso']} não existe.")
    return db.vinculos.update_one({"id_vinculo": id_vinculo}, {"$set": novos_dados}).modified_count


def deletar_vinculo(id_vinculo: int):
    return db.vinculos.delete_one({"id_vinculo": id_vinculo}).deleted_count
