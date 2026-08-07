from repositories.repositories import AlunoRepository

class AlunoServices():
    def consulta_alunos():
        alunos = AlunoRepository.consulta_tudo()

        resultado = []

        for aluno in alunos:
            resultado.append({
                "id": aluno.id,
                "nome": aluno.nome,
                "idade": aluno.idade,
                "email": aluno.email,
                "curso": aluno.curso,
                "ativo": aluno.ativo,
                "data_cadastro": aluno.data_cadastro.strftime("%d/%m/%Y %H:%M")
            })
        return resultado

    def cadastra_aluno(dados):
        return AlunoRepository.cadastra_um(dados)
        