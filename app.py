from flask import Flask, render_template, request, session
import random

app = Flask(__name__)
app.secret_key = 'clave_secreta_para_sesion'

@app.route('/', methods=['GET', 'POST'])
def jugar():
    # Inicializar juego si es nuevo
    if 'numero_secreto' not in session:
        session['numero_secreto'] = random.randint(1, 10)
        session['intentos'] = 4
        session['mensaje'] = "¡Adivina el número del 1 al 10!"
        session['terminado'] = False

    if request.method == 'POST' and not session['terminado']:
        intento = int(request.form['numero'])
        session['intentos'] -= 1

        if intento == session['numero_secreto']:
            session['mensaje'] = f"¡Felicidades! El número era {session['numero_secreto']}."
            session['terminado'] = True
        elif session['intentos'] == 0:
            session['mensaje'] = f"Perdiste. El número era {session['numero_secreto']}."
            session['terminado'] = True
        elif intento < session['numero_secreto']:
            session['mensaje'] = "Muy bajo. ¡Intenta de nuevo!"
        else:
            session['mensaje'] = "Muy alto. ¡Intenta de nuevo!"

    return render_template('index.html')

@app.route('/reiniciar')
def reiniciar():
    session.clear()
    return jugar()

if __name__ == '__main__':
    app.run(debug=True)