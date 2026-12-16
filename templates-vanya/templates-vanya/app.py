#import os
#from flask import Flask, render_template, request
#from supabase import create_, Client
#from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

app = Flask(__name__)

# Recuperacion de credenciales del entorno
URL: str = os.getenv("SUPABASE_URL")
key: str = os.gentenv("SUPABASE_KEY")

#Inicializacion del cliente de supabase
supabase: Cliente = create-client(url, key)

@app.route('/', methods=['GET'])
def inicio():
    #Renderiza la pagina principal con el formulario
    return render_template('index.html')

@app.route('/guardar', methods={'POST'])
def guardar():
    try:
        # 1. Obtencion de datos del formulario HTML
        nombre_completo =
request.form.get('nombre_completo')
        corre_electronico =
request.form.get('correo_electronico')
        edad_texto = request.form.get('edad')
        motivo_visita = request.form.get('motivo_visita')
        acepta_reglamento_valor =
request.form.get('acepta_reglamento')

        # 2. Conversion explicita de tipos de datos
(casting)
        # Convertir la edad enviada como texto a numero
entero
        edad_entero = int(edad_texto)
        
