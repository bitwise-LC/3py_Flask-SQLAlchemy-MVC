from flask import jsonify, request
from services.services import AlunoServices

class AlunoController():
    @staticmethod
    def index():
        return "Hello World!"
        

    @staticmethod
    def listar():
        resultado = AlunoServices.consulta_alunos()
        return jsonify(resultado)

    @staticmethod
    def cadastrar():
        dados = request.json
        if not dados:
            return jsonify({"erro": "JSON inválido"}), 400
        if len(dados.get("nome", "")) < 3:
            return jsonify({"erro": "Nome inválido"}), 400
        idade = dados.get("idade")
        if idade is None:
            return jsonify({"erro": "Idade obrigatória"}), 400
        if idade < 5:
            return jsonify({"erro": "Idade mínima é 5 anos"}), 400
        if idade > 120:
            return jsonify({"erro": "Idade inválida"}), 400
        email = dados.get("email")
        if not email:
            return jsonify({"erro": "Email obrigatório"}), 400
        if "@" not in email:
            return jsonify({"erro": "Email inválido"}), 400
        existe = AlunoServices.consultar_email(email)
        if existe:
            return jsonify({"erro": "Email já cadastrado"}), 400
        curso = dados.get("curso")
        if not curso:
            return jsonify({"erro": "Curso obrigatório"}), 400

        aluno = AlunoServices.cadastra_aluno(
            nome = dados["nome"],
            idade = idade,
            email = email,
            curso = curso,
            ativo = True
        )

        return jsonify({
            "mensagem": "Aluno cadastrado",
            "id": aluno.id
        })