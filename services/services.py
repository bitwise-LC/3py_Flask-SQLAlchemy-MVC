from repositories.repositories import AlunoRepository

class AlunoServices():
    @staticmethod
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

    @staticmethod
    def cadastra_aluno(**kwargs):
        aluno = AlunoRepository.cadastrar_aluno(kwargs)
        return aluno

    @staticmethod
    def consultar_email(email):
        return AlunoRepository.pesquisa_email(email)