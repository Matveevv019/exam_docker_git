README.md — Ejercicio 2: API Python + PostgreSQL con Docker
Descripción del proyecto

Este proyecto implementa una API sencilla usando Flask (Python) conectada a una base de datos PostgreSQL.
Cada vez que un usuario accede a la ruta principal (/), la aplicación:

Crea la tabla visitas si no existe.

Inserta un nuevo registro.

Muestra el número total de visitas registradas.

La aplicación se ejecuta dentro de contenedores utilizando Docker y Docker Compose.

Estructura del proyecto
exam_docker_git_Ej.2/
│── app.py
│── Dockerfile
│── docker-compose.yml
│── README.md

Archivos importantes
Dockerfile

Basado en python:3.12-slim

Instala Flask y psycopg2-binary

Copia el archivo app.py

Expone el puerto 5000

Ejecuta la aplicación con python app.py

docker-compose.yml

Incluye dos servicios:

1. web

Construido desde el Dockerfile

Levanta la API Flask

Expone el puerto 5000:5000 (o 5001:5000 según configuración)

Depende del servicio db

2. db

Basado en la imagen oficial postgres:15

Expone el puerto 5432

Variables de entorno necesarias:

POSTGRES_DB=testdb

POSTGRES_USER=postgres

POSTGRES_PASSWORD=postgres

1. Cómo levantar la aplicación

Desde la carpeta del proyecto:

Construir y ejecutar los contenedores
docker compose up --build


Esto hará:

Construir la imagen del servicio web

Descargar e iniciar PostgreSQL

Iniciar el servidor Flask

2. Acceder a la API

En el navegador, abre:

http://localhost:5001


(o el puerto que hayas configurado, por ejemplo: http://localhost:5001)

Deberías ver algo como:

Número de visitas registradas: 1


Cada vez que recargues la página, el número de visitas aumentará.

Comandos útiles
▶ Ver logs de los servicios
docker compose logs -f

▶ Ver logs solo del servicio web
docker compose logs web

▶ Ver logs solo del servicio db
docker compose logs db

Apagar y eliminar contenedores
docker compose down

Apagar + borrar volúmenes (resetea la base de datos)
docker compose down --volumes

Pruebas adicionales

Si quieres ver si PostgreSQL está funcionando, puedes usar:

docker exec -it postgres_db psql -U postgres -d testdb


Listar la tabla:

SELECT * FROM visitas;