from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def formulario():
    return render_template('index.html')

@app.route('/validacao', methods=['POST'])
def cadastro():

    nome = request.form.get('nome', '').strip().title()
    email = request.form.get('email', '').strip().lower()
    telefone = request.form.get('telefone', '').strip()
    cpf = request.form.get('cpf', '').strip()
    cidade = request.form.get('cidade', '').strip().title()
    estado = request.form.get('estado', '').strip().upper()
    curso = request.form.get('curso', '').strip()
    idade = request.form.get('idade', '').strip()
    senha = request.form.get('senha', '').strip()

    erros = []

    if not all([nome, email, telefone, cpf, cidade, estado, curso, idade, senha]):
        erros.append("Preencha todos os campos obrigatórios.")

    if len(nome) < 8:
        erros.append("Nome inválido.")

    if '@' not in email or '.com' not in email:
        erros.append("E-mail inválido.")

    telefone = telefone.replace("(", "").replace(")", "").replace("-", "").replace(" ", "")

    if len(telefone) != 11 or not telefone.isdigit():
        erros.append("Telefone inválido.")

    cpf = cpf.replace(".", "").replace("-", "")

    if len(cpf) != 11 or not cpf.isdigit():
        erros.append("CPF inválido.")

    if len(cidade) < 3:
        erros.append("Cidade inválida.")

    if len(estado) != 2 or not estado.isalpha():
        erros.append("Estado inválido.")

    if curso == "":
        erros.append("Curso inválido.")

    if not idade.isdigit():
        erros.append("Idade inválida.")
    elif int(idade) < 16:
        erros.append("Idade inválida.")

    possui_numero = False

    for caractere in senha:
        if caractere.isdigit():
            possui_numero = True

    if len(senha) < 8 or not possui_numero:
        erros.append("Senha muito fraca.")

    if erros:
        return "<br>".join(erros)

    return f"""
    <h2>Cadastro realizado com sucesso!</h2>

    Nome: {nome}<br>
    E-mail: {email}<br>
    Telefone: {telefone}<br>
    CPF: {cpf}<br>
    Cidade: {cidade}<br>
    Estado: {estado}<br>
    Curso: {curso}<br>
    Idade: {idade}<br>
    """

if __name__ == '__main__':
    app.run(debug=True)