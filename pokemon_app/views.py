from django.shortcuts import render
import requests

def buscar_pokemon(request):
    nombre = request.GET.get('nombre')
    data = None
    status_code = None
    mensaje = ""

    if nombre:
        url = f"https://pokeapi.co/api/v2/pokemon/{nombre.lower()}"
        try:
            response = requests.get(url)
            status_code = response.status_code

            if status_code == 200:
                data = response.json()
                mensaje = "Consulta exitosa"
            elif status_code == 404:
                mensaje = "Pokemon no encontrado"
            elif status_code == 500:
                mensaje = "Error en el servidor"
            elif status_code in [401, 403]:
                mensaje = "No autorizado"

        except Exception:
            mensaje = "Error en la solicitud"
            status_code = response.status_code

            if status_code == 200:
                data = response.json()
                mensaje = "Consulta exitosa"
            elif status_code == 404:
                mensaje = "Pokemon no encontrado"
            elif status_code == 500:
                mensaje = "Error en el servidor"
            elif status_code in [401, 403]:
                mensaje = "No autorizado"

        except Exception:
            mensaje = "Error en la solicitud"

    return render(request, 'pokemon.html', {
        'data': data,
        'status_code': status_code,
        'mensaje': mensaje
    })