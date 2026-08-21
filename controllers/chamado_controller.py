from flask import jsonify, request
from services.chamado_service import ChamadoService


class ChamadoController():

    @staticmethod
    def valida_dados(dados):

        if not dados:
            return jsonify({"erro": "JSON inválido"}), 400

        titulo = dados.get("titulo","")

        descricao = dados.get("descricao","")

        prioridade = dados.get("prioridade")

        if not titulo:
            return jsonify({"erro": "Título obrigatório"}), 400

        if len(titulo) < 5:
            return jsonify({"erro":"Título deve possuir pelo menos ""5 caracteres"}), 400

        if not descricao:
            return jsonify({"erro":"Descrição obrigatória"}), 400

        if len(descricao) < 10:
            return jsonify({"erro":"Descrição deve possuir pelo menos ""10 caracteres"}), 400

        if prioridade not in ["Baixa","Média","Alta"]:
            return jsonify({
                "erro":"Prioridade inválida"}), 400

        if dados.get("usuario_id") is None:
            return jsonify({"erro":"usuario_id obrigatório"}), 400

        return True



    @staticmethod
    def listar():

        return jsonify(ChamadoService.consulta_chamados()), 200



    @staticmethod
    def cadastrar():

        dados = request.json

        valida_dados = (ChamadoController.valida_dados(dados))

        if valida_dados is not True:
            return valida_dados

        try:

            chamado = (
                ChamadoService
                .cadastra_chamado(
                    titulo=dados["titulo"],
                    descricao=dados["descricao"],
                    prioridade=dados["prioridade"],
                    tecnico=dados.get("tecnico"),
                    usuario_id=dados["usuario_id"]
                )
            )

        except ValueError as erro:

            return jsonify({"erro": str(erro)}), 400

        except Exception:

            return jsonify({"erro":"Não foi possível cadastrar ""o chamado"}), 400

        return jsonify({
            "mensagem":"Chamado cadastrado",
            "id": chamado.id,
            "status":chamado.status
        }), 201



    @staticmethod
    def atualizar():

        dados = request.json

        if not dados:
            return jsonify({"erro": "JSON inválido"}), 400

        id = dados.get("id")

        if id is None:
            return jsonify({"erro": "Id obrigatório"}), 400

        valida_dados = (
            ChamadoController
            .valida_dados(dados)
        )

        if valida_dados is not True:
            return valida_dados

        try:

            chamado = (
                ChamadoService
                .atualiza_chamado(
                    id=id,
                    titulo=dados["titulo"],
                    descricao=dados["descricao"],
                    prioridade=dados["prioridade"],
                    tecnico=dados.get("tecnico"),
                    usuario_id=dados["usuario_id"]
                )
            )

        except ValueError as erro:

            return jsonify({"erro": str(erro)}), 400

        if not chamado:
            return jsonify({
                "erro":"Chamado não encontrado"}), 404

        return jsonify({
            "mensagem":"Chamado atualizado",
            "id": chamado.id
        }), 200



    @staticmethod
    def excluir():

        dados = request.json or {}

        id = (
            dados.get("id")
            or request.args.get("id")
        )

        if id is None:
            return jsonify({"erro": "Id obrigatório"}), 400

        chamado = (
            ChamadoService
            .exclui_chamado(id)
        )

        if not chamado:
            return jsonify({
                "erro":"Chamado não encontrado"}), 404

        return jsonify({
            "mensagem":"Chamado excluído",
            "id":chamado.id
        }), 200



    @staticmethod
    def iniciar(id):

        try:

            chamado = (
                ChamadoService
                .inicia_chamado(id)
            )

        except ValueError as erro:

            return jsonify({"erro": str(erro)}), 400

        if not chamado:
            return jsonify({"erro": "Chamado não encontrado"}), 404

        return jsonify({
            "mensagem": "Chamado iniciado",
            "id": chamado.id,
            "status": chamado.status
        }), 200



    @staticmethod
    def encerrar(id):

        try:

            chamado = (
                ChamadoService
                .encerra_chamado(id)
            )

        except ValueError as erro:

            return jsonify({"erro": str(erro)}), 400

        if not chamado:
            return jsonify({"erro": "Chamado não encontrado"}), 404

        return jsonify({
            "mensagem": "Chamado encerrado",
            "id": chamado.id,
            "status": chamado.status
        }), 200



    @staticmethod
    def abertos():

        return jsonify(ChamadoService.consulta_abertos()), 200



    @staticmethod
    def prioridade_alta():

        return jsonify(ChamadoService.consulta_prioridade_alta()), 200



    @staticmethod
    def estatisticas():

        return jsonify(ChamadoService.gera_estatisticas()), 200