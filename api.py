import requests

BASE_URL = "https://dragonball-api.com/api/characters"

def obtener_personajes():
    try:
        respuesta = requests.get(BASE_URL, timeout=10)

        # Verificar que la respuesta sea correcta
        if respuesta.status_code != 200:
            print("Error en la API:", respuesta.status_code)
            print(respuesta.text)
            return []

        datos = respuesta.json()

        # La API devuelve los personajes dentro de "items"
        return datos.get("items", [])

    except requests.exceptions.RequestException as e:
        print("Error de conexión:", e)
        return []

    except ValueError:
        print("La respuesta no es JSON válido")
        print(respuesta.text)
        return []
