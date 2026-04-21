from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Esta ruta es para cuando entras a http://127.0.0.1:5000/
@app.route('/')
def inicio():
    return redirect('/registro') # Esto te manda automáticamente a la página de registro

# Esta es la ruta que muestra el formulario y procesa los datos
@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        # Aquí capturamos lo que el usuario escribió
        usuario = request.form.get('usuario')
        password = request.form.get('contrasena')
        color = request.form.get('color')
        
        print(f"DATOS RECIBIDOS -> Usuario: {usuario}, Color: {color}")
        return f"<h1>¡Gracias {usuario}!</h1><p>Te has registrado con el color {color}</p><a href='/registro'>Volver</a>"

    # Si es un GET (entrar a la página), muestra el HTML
    return render_template('registro.html')

if __name__ == '__main__':
    app.run(debug=True)