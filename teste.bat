@echo off
chcp 65001 > nul
set BASE_URL=http://localhost:5000

echo ===================================================
echo INICIANDO TESTES NAS ROTAS DA APLICACAO FLASK
echo Target: %BASE_URL%
echo ===================================================
echo.

echo [1/8] GET / - (Página Inicial)
curl -X GET %BASE_URL%/
echo.
echo ---------------------------------------------------

echo [2/8] POST /alunos - (Cadastrar Aluno)
curl -X POST %BASE_URL%/alunos ^
  -H "Content-Type: application/json" ^
  -d "{\"nome\": \"Carlos Silva\", \"idade\": 25, \"email\": \"carlos@email.com\", \"curso\": \"Engenharia\"}"
echo.
echo ---------------------------------------------------

echo [3/8] GET /alunos - (Listar Alunos)
curl -X GET %BASE_URL%/alunos
echo.
echo ---------------------------------------------------

echo [4/8] PUT /alunos/1 - (Atualizar Aluno ID 1)
curl -X PUT %BASE_URL%/alunos/1 ^
  -H "Content-Type: application/json" ^
  -d "{\"nome\": \"Carlos Silva Editado\", \"idade\": 26, \"email\": \"carlos.editado@email.com\", \"curso\": \"Ciencia da Computacao\"}"
echo.
echo ---------------------------------------------------

echo [5/8] PATCH /alunos/1/desativar - (Desativar Aluno ID 1)
curl -X PATCH %BASE_URL%/alunos/1/desativar
echo.
echo ---------------------------------------------------

echo [6/8] PATCH /alunos/1/ativar - (Ativar Aluno ID 1)
curl -X PATCH %BASE_URL%/alunos/1/ativar
echo.
echo ---------------------------------------------------

echo [7/8] GET /estatisticas - (Obter Estatisticas)
curl -X GET %BASE_URL%/estatisticas
echo.
echo ---------------------------------------------------

echo [8/8] DELETE /alunos/1 - (Excluir Aluno ID 1)
curl -X DELETE %BASE_URL%/alunos/1
echo.
echo ---------------------------------------------------

echo ===================================================
echo TESTES CONCLUIDOS
echo ===================================================
pause