import requests

def main():
    print("Ejecutando script dentro del contenedor de docker")
    response = requests.get("https://api.github.com")
    if response.status_code == 200:
        print("Respuesta recibida correctamente")
        print("Cabeceras:", response.headers)
    else:
        print("Error en la petición:", response.status_code)

if __name__ == "__main__":
    main()