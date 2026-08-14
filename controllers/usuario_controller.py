from flask import jsonify, request
from services.usuario_service import UsuarioServices

class UsuarioController():
    @staticmethod
    def valida_dados(dados):
        if not dados:
            return jsonify({"erro": "JSON inválido"}), 400

        if not dados.get("nome"):
            return jsonify({"erro": "Nome obrigatório"}), 400

        if not dados.get("email"):
            return jsonify({"erro": "E-mail obrigatório"}), 400

        if "@" not in dados["email"]:
            return jsonify({"erro": "E-mail inválido"}), 400

        if not dados.get("setor"):
            return jsonify({"erro": "Setor obrigatório"}), 400

        return True


        
    @staticmethod
    def index():
        return "Hello World!"


        
    @staticmethod
    def listar():
        return jsonify(UsuarioServices.consulta_usuarios()), 200



    @staticmethod
    def cadastrar():
        dados = request.json

        valida_dados = UsuarioController.valida_dados(dados)

        if valida_dados is not True:
            return valida_dados

        if UsuarioServices.consulta_email(dados["email"]):
            return jsonify({"erro": "E-mail já cadastrado"}), 409

        try:
            usuario = (UsuarioServices.cadastra_usuario
                (
                    nome=dados["nome"],
                    email=dados["email"],
                    setor=dados["setor"]
                )
            )

        except Exception:
            return jsonify({"erro": "Não foi possível cadastrar o usuário"}), 400

        return jsonify({
            "mensagem": "Usuário cadastrado",
            "id": usuario.id
        }), 200



    @staticmethod #Pode serrt que op lgica-= a gahy     
    def atualizar(id):
        dados = request.json

        valida_dados = UsuarioController.valida_dados(dados)

        if valida_dados is not True:
            return valida_dados

        usuario = UsuarioServices.atualiza_usuario(
            id=id,
            nome=dados["nome"],
            email=dados["email"],
            setor=dados["setor"]
        )

        if not usuario:
            return jsonify({"erro": "Usuário não encontrado"}), 404

        return jsonify({
            "mensagem": "Usuário atualizado",
            "id": usuario.id
        })



    @staticmethod #msm esquemna
    def excluir(id):
        usuario = UsuarioServices.exclui_usuario(id)

        if not usuario:
            return jsonify({"erro": "Usuário não encontrado"}), 404
        
        return jsonify({
            "mensagem": "Usuário excluído",
            "id": usuario.id
        })



    @staticmethod
    def chamados():

        id = request.args.get("usuario_id")

        if id is None:
            return jsonify({"erro":"usuario_id obrigatório"}), 400

        usuario = (UsuarioServices.consulta_usuario(id))

        if not usuario:
            return jsonify({"erro":"Usuário não encontrado"}), 404

        resultado = []

        for chamado in usuario.chamados:

            resultado.append({
                "id": chamado.id,
                "titulo": chamado.titulo,
                "descricao": chamado.descricao,
                "prioridade": chamado.prioridade,
                "status": chamado.status,
                "tecnico": chamado.tecnico,
                "data_abertura": chamado.data_abertura.strftime("%d/%m/%Y %H:%M"),
                "usuario_id": chamado.usuario_id
            })

        return jsonify(resultado), 200



    @staticmethod
    def estatisticas():
        estatisticas = UsuarioServices.gera_estatisticas()
        return jsonify(estatisticas)