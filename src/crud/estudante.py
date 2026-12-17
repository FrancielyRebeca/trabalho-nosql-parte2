from src.config.db import db


def inserir_estudante(doc: dict):
    cpf = doc.get("cpf")
    if cpf is not None and not db.usuarios.find_one({"cpf": cpf}):
        raise ValueError(f"Integridade referencial: usuário com CPF {cpf} não existe.")
    db.estudantes.insert_one(doc)
    return doc["mat_estudante"]


def buscar_estudantes(filtro: dict | None = None):
    return list(db.estudantes.find(filtro or {}, {"_id": 0}))


def atualizar_estudante(mat_estudante: str, novos_dados: dict):
    novos_dados.pop("mat_estudante", None)
    if "cpf" in novos_dados and novos_dados["cpf"] is not None:
        if not db.usuarios.find_one({"cpf": novos_dados["cpf"]}):
            raise ValueError(f"Integridade referencial: usuário com CPF {novos_dados['cpf']} não existe.")
    return db.estudantes.update_one({"mat_estudante": mat_estudante}, {"$set": novos_dados}).modified_count


def deletar_estudante(mat_estudante: str):
    if db.vinculos.find_one({"mat_estudante": mat_estudante}) or db.cursa.find_one({"mat_estudante": mat_estudante}) or db.planos.find_one({"mat_estudante": mat_estudante}):
        raise ValueError(f"Integridade referencial: estudante {mat_estudante} possui vínculos, turmas ou planos.")
    return db.estudantes.delete_one({"mat_estudante": mat_estudante}).deleted_count
