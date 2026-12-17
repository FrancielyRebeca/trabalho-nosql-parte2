from pprint import pprint
from src.crud.curso import atualizar_curso, buscar_cursos, deletar_curso, inserir_curso
from src.crud.estudante import atualizar_estudante, buscar_estudantes, deletar_estudante, inserir_estudante
from src.crud.usuario import atualizar_usuario, buscar_usuarios, deletar_usuario, inserir_usuario
from src.crud.vinculo import atualizar_vinculo, buscar_vinculos, deletar_vinculo, inserir_vinculo
from src.seed.import_data import seed_all


def run_demo():
    seed_all()

    print("\n=== 1. CRUD USUÁRIO ===")
    cpf_teste = 99999999999
    deletar_usuario(cpf_teste) if buscar_usuarios({"cpf": cpf_teste}) else None
    inserir_usuario({
        "cpf": cpf_teste,
        "nome": "Franciely Rebeca Veras dos Santos",
        "data_nascimento": "2006-10-15",
        "email": ["franciely.santos@dcomp.ufs.br"],
        "telefone": ["79123456789"],
        "login": "teste_crud",
        "senha": "123",
    })
    print("Após INSERT:")
    pprint(buscar_usuarios({"cpf": cpf_teste}))
    atualizar_usuario(cpf_teste, {"nome": "Teste CRUD Atualizado"})
    print("Após UPDATE:")
    pprint(buscar_usuarios({"cpf": cpf_teste}))
    deletar_usuario(cpf_teste)
    print("Após DELETE (total encontrados):", len(buscar_usuarios({"cpf": cpf_teste})))

    print("\n=== 2. CRUD CURSO ===")
    db_cursos = buscar_cursos({"nome": "Engenharia de Software", "turno": "Noturno", "campus": "São Cristóvão", "nivel": "Graduação"})
    for c in db_cursos:
        deletar_curso(c["id_curso"])
    db_cursos_v = buscar_cursos({"nome": "Engenharia de Software", "turno": "Vespertino", "campus": "São Cristóvão", "nivel": "Graduação"})
    for c in db_cursos_v:
        deletar_curso(c["id_curso"])

    id_cur = inserir_curso({
        "nome": "Engenharia de Software",
        "grau": "Bacharelado",
        "turno": "Noturno",
        "campus": "São Cristóvão",
        "nivel": "Graduação",
    })
    print("Após INSERT:")
    pprint(buscar_cursos({"id_curso": id_cur}))
    atualizar_curso(id_cur, {"turno": "Vespertino"})
    print("Após UPDATE:")
    pprint(buscar_cursos({"id_curso": id_cur}))
    deletar_curso(id_cur)
    print("Após DELETE (total encontrados):", len(buscar_cursos({"id_curso": id_cur})))

    print("\n=== 3. CRUD ESTUDANTE & VÍNCULO ===")
    inserir_usuario({"cpf": 88888888888, "nome": "Aluno Teste", "login": "aluno_teste", "senha": "123"})
    inserir_estudante({"mat_estudante": "E999", "cpf": 88888888888, "mc": 8.5, "ano_ingresso": 2025})
    print("Estudante após INSERT:")
    pprint(buscar_estudantes({"mat_estudante": "E999"}))
    atualizar_estudante("E999", {"mc": 9.2})
    print("Estudante após UPDATE:")
    pprint(buscar_estudantes({"mat_estudante": "E999"}))

    id_vinc = inserir_vinculo({"mat_estudante": "E999", "curso": 1, "data_entrada": "2025-03-01", "status": "Ativo", "data_saida": None})
    print("Vínculo após INSERT:")
    pprint(buscar_vinculos({"id_vinculo": id_vinc}))
    atualizar_vinculo(id_vinc, {"status": "Formando"})
    print("Vínculo após UPDATE:")
    pprint(buscar_vinculos({"id_vinculo": id_vinc}))

    deletar_vinculo(id_vinc)
    print("Vínculo após DELETE:", len(buscar_vinculos({"id_vinculo": id_vinc})))
    deletar_estudante("E999")
    print("Estudante após DELETE:", len(buscar_estudantes({"mat_estudante": "E999"})))
    deletar_usuario(88888888888)


if __name__ == "__main__":
    run_demo()
