# CONCORDIA 12.0 para Railway

Esta demostración académica presenta tres vistas con cifras agregadas al 17 de diciembre de 2026. El caso integral recorre siete nodos. SECOP corresponde al filtro temático ANLA 2026 y FURAG a la política de gestión documental de 2022 a 2025. La aplicación no recibe documentos, preguntas libres ni credenciales. No se sincroniza con el programa local.

## Publicación opcional

1. Extrae este ZIP en una carpeta vacía. Conserva esta carpeta separada de CONCORDIA Local. Revisa primero el plan y los límites de consumo de tu cuenta. Railway puede generar cobros.
2. Crea un repositorio independiente con los ocho archivos de este ZIP en la raíz. En Railway elige un nuevo proyecto desde ese repositorio. También puedes usar la CLI de Railway instalada desde esta carpeta con los comandos siguientes.

       railway login
       railway init
       railway up

3. El servicio utiliza Dockerfile, railway.toml y el puerto PORT asignado por Railway. En la configuración de red del servicio genera un dominio solo si deseas acceso público. Cualquier persona con la URL podrá consultar la demo.
4. Comprueba /health, /api/demo?tema=integral, /api/demo?tema=secop y /api/demo?tema=furag. Abre la raíz del dominio para ver la interfaz. Si termina la sustentación, detén o elimina el servicio para evitar consumo adicional.

## Prueba local independiente

Desde esta carpeta con Python 3.12 en Windows

    py -3.12 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe app.py

Abre http://127.0.0.1:8080. El servidor de demostración escucha en todas las interfaces. Usa una red de confianza. Excluye .venv y __pycache__ del repositorio.
