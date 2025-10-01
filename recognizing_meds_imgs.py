#!/usr/bin/env python3
"""
Medical Image Recognition Project
Main entry point for the application
"""
import json
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    """Main function"""
    load_dotenv()
    
    print("Welcome to Medical Image Recognition Project!")
    print("Project initialized successfully.")

    # Initialize the client
    client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

    # Check if image file exists
    image_path = 'imgs/amoxicilina.jpg'  # Replace with your image file path
    if not os.path.exists(image_path):
        print(f"Error: Image file '{image_path}' not found.")
        return

    try:
        # image_bytes = None
        # Read the image file
        with open(image_path, 'rb') as f:
            image_bytes = f.read()

        prompt = "Analiza esta imagen de un medicamento y extrae la siguiente información en formato JSON exacto:\n"
        prompt += "{\n"
        prompt += '  "nombre": "nombre del medicamento",\n'
        prompt += '  "compuesto_activo": "principio activo principal",\n'
        prompt += '  "dosificacion": "dosis (ej: 500mg)",\n'
        prompt += '  "contenedor": "contenedor (ej: frasco)",\n'
        prompt += '  "presentacion": "presentación (ej: 20 comprimidos)",\n'
        prompt += '  "via_administracion": "vía de administración (ej: oral)",\n'
        prompt += '  "fabricante": "laboratorio o fabricante",\n'
        prompt += '  "confianza": 0.95\n'
        prompt += "}\n"
        prompt += "Si no puedes identificar algún campo, usa \"No identificado\". La confianza debe ser un número entre 0 y 1."
        prompt += "Si la imagen no es de un medicamento, usa \"Imagen no corresponde a un medicamento\" y no regreses el JSON."

        # Prepare the contents for the API call
        contents=[
            types.Part.from_bytes(
                mime_type="image/jpeg",
                data=image_bytes
            ),
            types.Part.from_text(
                text=prompt,
            )
        ]

        config = types.GenerateContentConfig(
            response_mime_type="application/json"
        )

        # Make the API call
        response = client.models.generate_content(
            model='gemini-2.5-flash',  # Updated model name
            contents=contents,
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

    except FileNotFoundError:
        print(f"Error: No se pudo encontrar el archivo '{image_path}'")
    except Exception as e:
        print(f"Error durante el procesamiento: {str(e)}")
    except json.JSONDecodeError:
        # If JSON parsing fails, print the raw response
        print("No se pudo parsear como JSON. Respuesta raw:")
        print(response.text)

if __name__ == "__main__":
    main()
