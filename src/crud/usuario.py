from src.config.db import db


def inserir_usuario(doc: dict):
    res = db.usuarios.insert_one(doc)
    return res.inserted_id


def buscar_usuarios(filtro: dict | None = None):
    return list(db.usuarios.find(filtro or {}, {"_id": 0}))


def atualizar_usuario(cpf, novos_dados: dict):
    novos_dados.pop("cpf", None)
    return db.usuarios.update_one({"cpf": cpf}, {"$set": novos_dados}).modified_count


def deletar_usuario(cpf):
    if db.professores.find_one({"cpf": cpf}) or db.estudantes.find_one({"cpf": cpf}):
        raise ValueError(f"Integridade referencial: usuário com CPF {cpf} possui vínculo com professor ou estudante.")
    return db.usuarios.delete_one({"cpf": cpf}).deleted_count
