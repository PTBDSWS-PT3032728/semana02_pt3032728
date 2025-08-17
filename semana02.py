from flask import Flask, request
app = Flask(__name__)

#Tela inicial com uma função simples que retorna um "Hello World".
@app.route('/') #Rota padrão do site (inicial)
def hello_world(): #Função
    return '''
        <h1>Avaliação contínua: Aula 030</h1>
        <ul>
            <li><a href="/">Home</a></li>
            <li><a href="/user/Eduardo Silva/PT3032728/IFSP">Identificação</a></li>
            <li><a href="/contextorequisicao">Contexto da requisição</a></li></ul>'''
            #Utilizar ''' representa retorno de strings de várias linhas.
            #Por ser uma página html, pode-se utilizar tags do html, então, para a navegação foi-se utilizado hrefs

@app.route('/user/<nome>/<prontuario>/<instituicao>') #Rota que recebe nome, prontuario e instituição do usuário
def identificacao(nome, prontuario, instituicao): #Função que recebe esses atributos como parâmetros e retorna
    #Utilizar f antes da string, indica que será utilizado f-strings (permitindo inserir variáveis diretamente nas strings sem precisar de .format() ou concatenar)
    return f'''
        <h1>Avaliação contínua: Aula 030</h1>
        <h2>Aluno: {nome}</h2>
        <h2>Prontuário: {prontuario}</h2>
        <h2>Instituição: {instituicao}</h2>
        <p><a href="/">Voltar</a></p>'''  #href para voltar a página inicial

@app.route('/contextorequisicao') #Rota de contexto da requisição do cliente ao servidor. O request serve para coletar dados que o servidor recebe do usuário
def contexto():
    navegador = request.headers.get('User-Agent') #O User-Agent apresenta os dados do navegador e o sistema operacional utilizado, armazenados na variável navegador.
    #headers é o cabeçalho http que o cliente envia para o servidor, a partir dele é possível coletar algumas informações
    ipPcRemoto = request.remote_addr #request do ip do pc de quem acessa a página, armazenado na variável ipPcRemoto
    host = request.host #request do nome da host da página, armazenado na variável host
    return f'''
        <h1>Avaliação contínua: Aula 030</h1>
        <h2>Seu navegador é: {navegador}</h2>
        <h2>O IP do computador remoto é: {ipPcRemoto}</h2>
        <h2>O host da aplicação é: {host}</h2>
        <p><a href="/">Voltar</a></p>'''