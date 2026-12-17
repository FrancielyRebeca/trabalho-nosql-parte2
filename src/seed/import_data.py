from src.config.db import db
from src.schema.setup_collections import setup_collections


def _upsert(col, filtro: dict, doc: dict):
    col.update_one(filtro, {"$set": doc}, upsert=True)


def seed_all():
    setup_collections()

    departamentos = [
        {"cod_depto": "DCOMP", "nome": "Departamento de Computação", "chefe": "P100", "orcamento": 10000.0, "comissal": 1000.0},
        {"cod_depto": "DCOM2", "nome": "Departamento de Computação", "chefe": None, "orcamento": 5000.0, "comissal": 0.0},
        {"cod_depto": "DMA", "nome": "Departamento de Matemática", "chefe": "P600", "orcamento": 20000.0, "comissal": 1000.0},
        {"cod_depto": "DFI", "nome": "Departamento de Física", "chefe": "P1400", "orcamento": 50000.0, "comissal": 1000.0},
        {"cod_depto": "DECAT", "nome": "Departamento de Estatística e Ciências Atuarias", "chefe": "P1100", "orcamento": 10000.0, "comissal": 1000.0},
        {"cod_depto": "DEL", "nome": "Departamento de Engenharia Elétrica", "chefe": None, "orcamento": None, "comissal": 0.0},
    ]
    for d in departamentos:
        _upsert(db.departamentos, {"cod_depto": d["cod_depto"]}, d)

    usuarios = [
        (11111111100, "Prof A", "1980-03-05", ["profA@email.com"], ["99998888", "88889999"], "profa", "senha1"),
        (11111111101, "Prof B", "1980-07-23", ["profB@email.com", "pB@mail.com"], None, "profb", "senha2"),
        (11111111102, "Prof C", "1987-05-12", ["profc@email.com"], ["99998885", "84389999"], "profc", "senha3"),
        (11111111103, "Prof D", "1975-01-22", None, None, "profd", "senha4"),
        (11111111104, "Prof E", "1980-04-25", ["profE@email.com"], ["99298888", "88889999"], "profe", "senha5"),
        (11111111105, "Prof F", "1960-03-05", ["profF@email.com"], ["89998888", "98889999"], "proff", "senha6"),
        (11111111106, "Prof G", "1981-03-05", ["profG@email.com"], ["99978888", "86889999"], "profg", "senha7"),
        (11111111107, "Prof H", "1972-08-03", ["profh@email.com"], ["90998888", "88889999"], "profh", "senha8"),
        (11111111108, "Prof A", "1986-04-01", ["profA2@email.com"], ["90998088", "81889999"], "profam", "senha9"),
        (11111111109, "Prof I", "1980-03-05", ["profI@email.com"], None, "profi", "sennha10"),
        (11111111110, "Prof F", "1981-09-05", ["profFF@email.com"], ["99668888", "88329999"], "proffd", "senha12"),
        (11111111111, "Prof K", "1980-03-04", ["profK@email.com"], ["79998888", "97889999"], "profk", "senha11"),
        (11111111112, "Prof I", "1980-03-05", ["profI@email.com"], ["93998888", "92889999"], "profim", "senha13"),
        (11111111113, "Prof G", "1954-06-15", ["profGA@email.com"], ["97698888", "88129999"], "profgf", "senha14"),
        (11111111114, "Prof P", "1989-11-05", ["profP@email.com"], ["99128888", "88339999"], "profp", "senha15"),
        (22222222201, "Steve Jobs", "1990-03-05", ["steve@email.com", "steve@apple.com"], None, "steve", "s1"),
        (22222222202, "Paul Bell", "1999-09-15", ["bell@email.com"], None, "paul", "s2"),
        (22222222203, "Alan Turing", "1912-07-23", None, None, "alan", "s3"),
        (22222222204, "John Hopcroft", "1939-10-07", ["hopcroft@lfc.com"], None, "john", "s4"),
        (22222222205, "Ada Lovelace", "1985-11-27", None, None, "ada", "s5"),
        (22222222206, "Grace Hooper", "1996-12-10", ["hooper@linguagens.com"], None, "grace", "s5"),
        (22222222207, "Charles Babbage", "1971-12-26", None, None, "charles", "s6"),
        (22222222208, "Musa al-Khwarizmi", "1950-12-26", None, None, "musa", "s7"),
        (22222222209, "Cesar Lattes", "1924-06-11", ["cesar@cnpq.com", "lattes@curriculo.com"], None, "lattes", "s8"),
        (22222222210, "Donald Knuth", "1938-01-10", ["knuth@algorithms.com"], None, "knuth", "s9"),
        (22222222211, "Abraham Silberschatz", "1956-01-10", ["silberchatz@sgbd.com"], None, "abraham", "s10"),
        (22222222212, "Elmasri Navathe", "1944-03-24", None, None, "elmasri", "s11"),
        (22222222213, "Ramakrishnam Raghu", "1965-08-22", None, None, "raghu", "s12"),
    ]
    for cpf, nome, nasc, email, tel, login, senha in usuarios:
        doc = {
            "cpf": cpf,
            "nome": nome,
            "data_nascimento": nasc,
            "email": email,
            "telefone": tel,
            "login": login,
            "senha": senha,
        }
        _upsert(db.usuarios, {"cpf": cpf}, doc)

    professores = [
        ("P100", 11111111100, "DCOMP", "Doutorado", None, "20h", 2000.0),
        ("P200", 11111111101, "DCOMP", "Doutorado", None, "20h", 2000.0),
        ("P300", 11111111102, "DCOMP", "Doutorado", None, "40h", 4000.0),
        ("P400", 11111111103, "DCOMP", "Mestrado", None, "20h", 2000.0),
        ("P500", 11111111104, "DCOMP", "Mestrado", None, "40h", 4000.0),
        ("P600", 11111111105, "DMA", "Especialização", None, "20h", 1500.0),
        ("P700", 11111111106, "DFI", "Mestrado", None, "40h", 4000.0),
        ("P800", 11111111107, "DCOMP", "Mestrado", None, "40h", 2000.0),
        ("P900", 11111111108, "DCOMP", "Mestrado", None, "DE", 2000.0),
        ("P1000", 11111111109, "DCOMP", "Doutorado", None, "DE", 6000.0),
        ("P1100", 11111111110, "DECAT", "Graduação", None, "20h", 1000.0),
        ("P1200", 11111111111, "DMA", "Mestrado", None, "20h", 2000.0),
        ("P1300", 11111111112, "DMA", "Doutorado", None, "20h", 2500.0),
        ("P1400", 11111111113, "DFI", "Doutorado", None, "40h", 4000.0),
        ("P1500", 11111111114, "DCOM2", "Doutorado", None, "DE", 6000.0),
    ]
    for mat_p, cpf, depto, form, adm, jorn, sal in professores:
        doc = {
            "mat_professor": mat_p,
            "cpf": cpf,
            "departamento": depto,
            "formacao": form,
            "data_admissao": adm,
            "tipo_jornada_trabalho": jorn,
            "salario": sal,
        }
        _upsert(db.professores, {"mat_professor": mat_p}, doc)

    estudantes = [
        ("E101", 22222222201, 7.0, 2021),
        ("E102", 22222222202, 8.3, 2021),
        ("E103", 22222222203, 6.7, 2021),
        ("E104", 22222222204, 0.0, 2021),
        ("E105", 22222222205, 9.0, 2022),
        ("E106", 22222222206, 7.7, 2022),
        ("E107", 22222222207, 5.5, 2022),
        ("E108", 22222222208, 6.5, 2023),
        ("E109", 22222222209, 6.0, 2023),
        ("E110", 22222222210, 2.1, 2023),
        ("E111", 22222222211, 3.3, 2023),
        ("E112", 22222222212, 4.5, 2024),
        ("E113", 22222222213, 8.1, 2024),
    ]
    for mat_e, cpf, mc, ano_ing in estudantes:
        doc = {"mat_estudante": mat_e, "cpf": cpf, "mc": mc, "ano_ingresso": ano_ing}
        _upsert(db.estudantes, {"mat_estudante": mat_e}, doc)

    cursos = [
        {"id_curso": 1, "nome": "Ciência da Computação", "grau": "Bacharelado", "turno": "Vespertino", "campus": "São Cristóvão", "nivel": "Graduação"},
        {"id_curso": 2, "nome": "Sistemas de Informação", "grau": "Bacharelado", "turno": "Noturno", "campus": "São Cristóvão", "nivel": "Graduação"},
        {"id_curso": 3, "nome": "Sistemas de Informação", "grau": "Bacharelado", "turno": "Matutino", "campus": "Itabaiana", "nivel": "Graduação"},
        {"id_curso": 4, "nome": "Engenharia de Computação", "grau": "Bacharelado", "turno": "Vespertino", "campus": "São Cristóvão", "nivel": "Graduação"},
        {"id_curso": 5, "nome": "Inteligência Artificial", "grau": "Bacharelado", "turno": "Vespertino", "campus": "São Cristóvão", "nivel": "Graduação"},
    ]
    for c in cursos:
        _upsert(db.cursos, {"id_curso": c["id_curso"]}, c)

    vinculos = [
        (1, "E101", 3, None, "Ativo", None),
        (2, "E102", 2, None, "Ativo", None),
        (3, "E103", 1, None, "Ativo", None),
        (4, "E104", 4, None, "Ativo", None),
        (5, "E105", 1, None, "Ativo", None),
        (6, "E106", 1, None, "Ativo", None),
        (7, "E107", 1, None, "Ativo", None),
        (8, "E108", 5, None, "Ativo", None),
        (9, "E109", 1, None, "Ativo", None),
        (10, "E110", 5, None, "Ativo", None),
        (11, "E111", 4, None, "Ativo", None),
        (12, "E112", 2, None, "Ativo", None),
        (13, "E113", 2, None, "Ativo", None),
    ]
    for id_v, mat_e, cur, d_ent, st, d_sai in vinculos:
        doc = {
            "id_vinculo": id_v,
            "mat_estudante": mat_e,
            "curso": cur,
            "data_entrada": d_ent,
            "status": st,
            "data_saida": d_sai,
        }
        _upsert(db.vinculos, {"id_vinculo": id_v}, doc)

    for i in range(1, 6):
        _upsert(db.projetos, {"id_projeto": i}, {"id_projeto": i, "descricao": f"Projeto {i}"})

    planos = [
        (1, "P100", "E103", 2018),
        (2, "P200", "E105", 2018),
        (3, "P300", "E106", 2018),
        (4, "P500", "E107", 2018),
        (5, "P600", "E108", 2018),
        (1, "P100", "E109", 2018),
    ]
    for id_p, mat_p, mat_e, ano in planos:
        doc = {"id_projeto": id_p, "mat_professor": mat_p, "mat_estudante": mat_e, "ano": ano}
        _upsert(db.planos, {"mat_estudante": mat_e, "ano": ano}, doc)

    disciplinas = [
        ("COMP0196", "Fundamentos da Computação", None, 4, "DCOMP"),
        ("COMP0197", "Programação Imperativa", None, 6, "DCOMP"),
        ("COMP0198", "Programação Orientada à Objetos", "COMP0197", 4, "DCOMP"),
        ("COMP0199", "Programação Declarativa", "COMP0197", 4, "DCOMP"),
        ("COMP0212", "Estrutura de Dados I", "COMP0197", 6, "DCOMP"),
        ("COMP0213", "Estrutura de Dados II", "COMP0212", 4, "DCOMP"),
        ("COMP0222", "Inteligência Artificial", "COMP0199", 4, "DCOMP"),
        ("COMP0233", "Lógica para Computação", None, 4, "DCOMP"),
        ("COMP0279", "Desenvolvimento de Software I", "COMP0197", 4, "DCOMP"),
        ("COMP0280", "Desenvolvimento de Software II", "COMP0279", 4, "DCOMP"),
        ("COMP0281", "Desenvolvimento de Software III", "COMP0280", 4, "DCOMP"),
        ("COMP0298", "Redes de Computadores", None, 4, None),
        ("COMP0311", "Banco de dados", "COMP0213", 4, "DCOMP"),
        ("COMP0326", "Sistemas Distribuídos", "COMP0298", 4, "DCOMP"),
        ("MAT0064", "Cálculo I", None, 6, "DMA"),
        ("MAT0065", "Cálculo II", None, 6, "DMA"),
        ("MAT0096", "Cálculo Numérico", None, 4, "DMA"),
        ("FISI0050", "Física A", None, 4, "DFI"),
        ("FISI0051", "Física B", "FISI0050", 4, "DFI"),
    ]
    for cod, nome, pre, cred, depto in disciplinas:
        doc = {"cod_disc": cod, "nome": nome, "pre_req": pre, "creditos": cred, "depto_responsavel": depto}
        _upsert(db.disciplinas, {"cod_disc": cod}, doc)

    semestres = [
        {"ano": 2017, "semestre": 2, "data_inicio": None, "data_fom": None},
        {"ano": 2019, "semestre": 1, "data_inicio": None, "data_fom": None},
    ]
    for s in semestres:
        _upsert(db.semestres, {"ano": s["ano"], "semestre": s["semestre"]}, s)

    turmas = [
        (1, "COMP0212", 1, 2017, 2), (2, "COMP0213", 1, 2017, 2), (3, "COMP0311", 1, 2017, 2),
        (4, "COMP0198", 1, 2017, 2), (5, "COMP0199", 1, 2017, 2), (6, "COMP0233", 1, 2017, 2),
        (7, "COMP0196", 1, 2017, 2), (8, "COMP0197", 1, 2017, 2), (9, "COMP0279", 1, 2017, 2),
        (10, "COMP0280", 1, 2017, 2), (11, "COMP0281", 1, 2017, 2), (12, "COMP0298", 1, 2017, 2),
        (13, "COMP0326", 2, 2017, 2), (14, "MAT0096", 1, 2017, 2), (15, "MAT0064", 1, 2017, 2),
        (16, "MAT0096", 2, 2017, 2), (17, "MAT0096", 3, 2017, 2), (18, "MAT0065", 1, 2017, 2),
        (19, "FISI0050", 1, 2017, 2), (20, "COMP0199", 2, 2017, 2), (21, "COMP0233", 2, 2017, 2),
        (22, "COMP0222", 1, 2017, 2), (23, "MAT0065", 1, 2019, 1), (24, "FISI0050", 1, 2019, 1),
        (25, "COMP0199", 2, 2019, 1), (26, "COMP0233", 2, 2019, 1), (27, "COMP0222", 1, 2019, 1),
    ]
    for id_t, cod, num, ano, sem in turmas:
        doc = {"id_turma": id_t, "cod_disc": cod, "numero": num, "ano": ano, "semestre": sem}
        _upsert(db.turmas, {"id_turma": id_t}, doc)

    leciona = [
        (1, "P100"), (2, "P100"), (3, "P100"), (4, "P200"), (5, "P200"), (6, "P300"),
        (7, "P300"), (8, "P300"), (9, "P400"), (10, "P400"), (11, "P400"), (12, "P500"),
        (13, "P500"), (14, "P600"), (15, "P600"), (16, "P900"), (17, "P1300"), (18, "P1200"),
        (19, "P700"), (20, "P1500"), (21, "P1500"), (22, "P100"),
    ]
    for id_t, mat_p in leciona:
        _upsert(db.leciona, {"id_turma": id_t, "mat_professor": mat_p}, {"id_turma": id_t, "mat_professor": mat_p})

    cursa = [
        ("E112", 7, 4.1), ("E102", 7, 10.0), ("E104", 7, 7.0), ("E109", 7, 8.0),
        ("E112", 8, 5.5), ("E102", 8, 10.0), ("E107", 8, 9.0), ("E108", 8, 8.5), ("E109", 8, 10.0),
        ("E104", 5, 8.7), ("E109", 5, None), ("E110", 20, 5.5), ("E111", 20, 10.0),
        ("E101", 2, 10.0), ("E107", 2, 10.0), ("E106", 2, 10.0), ("E104", 2, 10.0), ("E105", 2, 10.0),
        ("E101", 22, None), ("E111", 22, None), ("E106", 22, 9.5), ("E108", 22, 9.5), ("E109", 22, 9.5), ("E110", 22, 8.1),
        ("E112", 6, None), ("E102", 6, None), ("E104", 6, None), ("E106", 6, None), ("E107", 6, None),
        ("E108", 21, None), ("E109", 21, None), ("E111", 21, None),
        ("E106", 9, None), ("E110", 9, None), ("E111", 9, None), ("E108", 9, None),
        ("E108", 11, None), ("E107", 11, None), ("E110", 11, None),
        ("E101", 12, 9.5), ("E111", 12, 7.6), ("E110", 12, 7.7),
        ("E106", 3, 9.0), ("E110", 3, None), ("E101", 3, 7.0), ("E102", 3, 2.5), ("E107", 3, 3.2),
        ("E101", 13, 8.0), ("E111", 13, 8.0), ("E109", 13, 4.0),
        ("E101", 15, 4.0), ("E111", 15, 3.5), ("E107", 15, 2.0), ("E102", 15, 8.0), ("E112", 15, 6.0),
        ("E106", 18, 6.0), ("E111", 18, 7.5), ("E109", 18, 6.0), ("E110", 18, 9.0),
        ("E102", 14, 7.5), ("E104", 14, 6.0), ("E106", 16, 10.0), ("E107", 16, 0.0), ("E108", 16, 9.0), ("E110", 17, 8.5),
        ("E101", 23, 8.0), ("E105", 23, 8.0), ("E109", 23, 4.0),
        ("E101", 24, 4.0), ("E110", 24, 3.5), ("E107", 24, 2.0), ("E102", 24, 8.0), ("E111", 24, 6.0),
        ("E106", 25, 6.0), ("E111", 25, 7.5), ("E109", 25, 6.0), ("E112", 25, 9.0),
    ]
    for mat_e, id_t, nota in cursa:
        _upsert(db.cursa, {"mat_estudante": mat_e, "id_turma": id_t}, {"mat_estudante": mat_e, "id_turma": id_t, "nota": nota})

    print("Carga inicial concluída com sucesso.")


if __name__ == "__main__":
    seed_all()
