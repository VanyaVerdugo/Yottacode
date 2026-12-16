import os
from flask import Flask, render_template, request
from supabase import create_client, Client
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

app = Flask(__name__)

# Recuperacion de credenciales del entormo
url: str = os.getenv("SUPABASE_URL")
key: str = os.getenv("SUPABASE_KEY")

# Inicializacion del cliente de supabase
supabase: Client = create_client(url, key)

@app. route['GET'])
def inicio():
  #Renderiza la pagina principal con el formulario
  return rendeer_template('index.html')
  
