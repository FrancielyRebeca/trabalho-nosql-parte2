# Mapeamento do Schema `universidade` para MongoDB

Todas as 16 tabelas do script relacional `universidade` foram mapeadas para coleções no banco `universidade_nosql` (`src/schema/setup_collections.py`) e populadas com os dados iniciais (`src/seed/import_data.py`):

| Tabela Relacional (`universidade`) | Coleção MongoDB | Chave / Índice Único | Restrições Aplicadas (`$jsonSchema` + Aplicação) |
| :--- | :--- | :--- | :--- |
| `usuario` | `usuarios` | `cpf` (único), `login` (único, esparso) | `required: [cpf, nome]`, `nome` até 100 chars, `email` e `telefone` como arrays, bloqueio de delete se referenciado por professor/estudante |
| `departamento` | `departamentos` | `cod_depto` (único) | `required: [cod_depto, nome]`, `orcamento > 0` quando informado |
| `professor` | `professores` | `mat_professor` (único), `cpf` (único, esparso) | `required: [mat_professor]`, `formacao` e `tipo_jornada_trabalho` em `enum` |
| `curso` | `cursos` | `id_curso` (único), `[nome, turno, campus, nivel]` (único) | `required: [id_curso, nome, turno]`, `grau`, `turno` e `nivel` em `enum`, bloqueio de delete se houver vínculo |
| `estudante` | `estudantes` | `mat_estudante` (único), `cpf` (único, esparso) | `required: [mat_estudante]`, valida existência do `cpf` em `usuarios` e bloqueia delete com dependências |
| `vinculo` | `vinculos` | `id_vinculo` (único) | `required: [id_vinculo]`, `status` em `enum`, valida `mat_estudante` em `estudantes` e `curso` em `cursos` |
| `projeto` | `projetos` | `id_projeto` (único) | `required: [id_projeto]` |
| `plano` | `planos` | `[mat_estudante, ano]` (único) | `required: [mat_estudante, ano]` |
| `disciplina` | `disciplinas` | `cod_disc` (único) | `required: [cod_disc, nome]`, `creditos` entre `1` e `11` |
| `semestre` | `semestres` | `[ano, semestre]` (único) | `required: [ano, semestre]` |
| `sala` | `salas` | `id_sala` (único) | `required: [id_sala]` |
| `horario` | `horarios` | `id_horario` (único) | `required: [id_horario, dia, slot]` |
| `turma` | `turmas` | `id_turma` (único), `[cod_disc, numero, semestre, ano]` (único) | `required: [id_turma, cod_disc]` |
| `leciona` | `leciona` | `[id_turma, mat_professor]` (único) | `required: [id_turma, mat_professor]` |
| `alocacao` | `alocacoes` | `[id_turma, id_horario]` (único), `[id_horario, id_sala]` (único, esparso) | `required: [id_turma, id_horario]` |
| `cursa` | `cursa` | `[mat_estudante, id_turma]` (único) | `required: [mat_estudante, id_turma]` |
