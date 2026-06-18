from flask import Flask, render_template, request
from classifier import predizer_risco

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    score_resultado = None
    dados_preenchidos = {}

    if request.method == 'POST':
        try:
            estresse = float(request.form.get('nivel_estresse'))
            ansiedade = float(request.form.get('nivel_ansiedade'))
            dependencia = float(request.form.get('nivel_dependencia'))

            dados_preenchidos = {
                'nivel_estresse': estresse,
                'nivel_ansiedade': ansiedade,
                'nivel_dependencia': dependencia
            }

            score_resultado = predizer_risco(estresse, ansiedade, dependencia)

        except Exception as e:
            score_resultado = f"Erro ao calcular: {str(e)}"

    return render_template('index.html', resultado=score_resultado, dados=dados_preenchidos)

if __name__ == '__main__':
    app.run(debug=True)