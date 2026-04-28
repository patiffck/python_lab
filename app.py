from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    resultado = ""
    erro = ""

    if request.method == "POST":
        idade = request.form.get("idade")

        if not idade:
            erro = "Digite uma idade válida"
        else:
            try:
                idade = int(idade)

                if idade >= 18:
                    resultado = "Você é maior de idade"
                else:
                    resultado = "Você é menor de idade"

            except:
                erro = "Digite apenas números"

    return render_template("index.html", resultado=resultado, erro=erro)

if __name__ == "__main__":
    app.run(debug=True)