from flask import Flask, render_template, request, url_for, redirect
app = Flask(__name__)

insetos=[]

@app.route('/')
def index():
    return render_template('index.html', insetos=insetos)

@app.route('/cadastrar', methods=['POST', 'GET'])
def novo_inseto():
    if request.method == 'POST':
        nome = request.form.get('nome')
        cientifico = request.form.get('cientifico')
        local = request.form.get('local')
        descricao = request.form.get('descricao')
        imagem = request.form.get('imagem')

        novo = {
            'nome': nome,
            'cientifico': cientifico,
            'local': local,
            'descricao': descricao,
            'imagem': imagem
        }

        insetos.append(novo)
        return redirect(url_for('index'))

    return render_template('form.html')


if __name__=='__main__':
    app.run(debug=True)

