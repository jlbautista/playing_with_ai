import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

myfile = client.files.upload(file='audios/01-07-2025-paciente-1.m4a')

prompt = 'Transcribe el archivo de audio. Formatea la transcripción en JSON con los siguientes campos:\n'
prompt += '{\n'
prompt += '  "datos_basicos": [\n'
prompt += '  "  nombre_completo": "nombre del paciente",\n'
prompt += '  "  genero": "género del paciente",\n'
prompt += '  "  tipo_sangre": "tipo de sangre (ej: O+)",\n'
prompt += '  "  alergias": "identificar alergias o marcar como \"negadas\"",\n'
prompt += '  "  fecha_ingreso": "fecha de ingreso (ej: 01/01/2020)",\n'
prompt += '  "  habitacion": "número de habitación (ej: 101)",\n'
prompt += '  "]",\n'
prompt += '  "resumen_examinacion": "transcripción del resumen de examinación",\n'
prompt += '}\n'

config = types.GenerateContentConfig(
    response_mime_type="application/json"
)

response = client.models.generate_content(
  model='gemini-2.5-flash',
  contents=[prompt, myfile],
  config=config
)

json_response = json.loads(response.text)

# Print the response
print("\nRespuesta del análisis:")
formated_json = json.dumps(
    json_response, 
    indent=2,
    ensure_ascii=False,
    sort_keys=False
)
print(formated_json)