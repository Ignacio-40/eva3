Tienda de Juegos de Mesa

Descripción del proyecto

Este proyecto consiste en una aplicación web desarrollada con Django para una tienda de juegos de mesa. Permite revisar un catálogo de juegos disponibles, consultar sus detalles, crear cuentas de usuario, iniciar sesión y realizar pedidos.

También cuenta con una API REST que permite consultar información de los juegos y categorías, además de gestionar pedidos mediante autenticación JWT.

Aplicación desplegada

URL: https://tienda-juegos-mesa-lodf.onrender.com

Repositorio: https://github.com/Ignacio-40/eva3

Integrante

Nombre: Ignacio Torres

Tecnologías utilizadas

- Python 3.13
- Django 6.1.3
- Django REST Framework
- Simple JWT
- Bootstrap 5.3
- HTML y CSS
- SQLite para el desarrollo local
- PostgreSQL para producción
- Render para el despliegue

Funcionalidades principales

La aplicación permite registrar usuarios, iniciar y cerrar sesión, revisar el catálogo de juegos y consultar los detalles de cada producto.

Los usuarios registrados pueden realizar pedidos, siempre que exista stock disponible. El sistema valida las cantidades, descuenta automáticamente las unidades compradas y permite consultar el historial de pedidos de cada cuenta.

También cuenta con un administrador para gestionar los juegos, las categorías y los pedidos.

Instalación y ejecución local

Para ejecutar el proyecto localmente, primero se debe clonar el repositorio utilizando:

git clone https://github.com/Ignacio-40/eva3.git

Luego se debe ingresar a la carpeta del proyecto utilizando:

cd eva3

Después se crea un entorno virtual con:

python -m venv .venv

En Windows se activa con:

.venv\Scripts\activate

Una vez activado el entorno virtual, se instalan las dependencias con:

pip install -r requirements.txt

Luego se ejecutan las migraciones de Django con:

python manage.py migrate

Finalmente, se inicia el servidor local con:

python manage.py runserver

La aplicación estará disponible en http://127.0.0.1:8000/.

Usuarios de prueba

Para probar las distintas funciones de la aplicación se encuentran disponibles los siguientes usuarios:

| Usuario | Contraseña |
|---|---|
| admin | Inacap.2026 |
| bodega | Inacap.2026 |
| cliente1 | Inacap.2026 |
| cliente2 | Inacap.2026 |

API REST

La aplicación cuenta con una API pública y otra privada.

La API pública no necesita autenticación y permite consultar las categorías y los juegos disponibles.

GET /api/categorias/: permite consultar las categorías disponibles.

GET /api/juegos/: permite consultar los juegos disponibles.

GET /api/juegos/<id>/: permite consultar los detalles de un juego específico.

La consulta de juegos permite filtrar por categoría mediante el parámetro categoria y buscar por nombre mediante el parámetro buscar.

Ejemplo de consulta: https://tienda-juegos-mesa-lodf.onrender.com/api/juegos/?buscar=monopoly

Autenticación JWT

La API privada utiliza autenticación JWT para controlar el acceso a sus funcionalidades.

POST /api/token/: permite obtener los tokens de acceso y actualización.

POST /api/token/refresh/: permite renovar el token de acceso.

El token de acceso tiene una duración de 30 minutos y el token de actualización de un día.

Endpoints privados

Estos endpoints requieren un token de acceso enviado en la cabecera Authorization.

GET /api/pedidos/: permite consultar los pedidos del usuario autenticado.

POST /api/pedidos/: permite registrar un nuevo pedido.

GET /api/pedidos/<id>/: permite consultar un pedido propio.

PATCH /api/juegos/<id>/: permite modificar un juego mediante un usuario con los permisos correspondientes.

Para consultar los pedidos se debe realizar una solicitud GET a https://tienda-juegos-mesa-lodf.onrender.com/api/pedidos/ utilizando el token de acceso.

Para registrar un pedido se utiliza una solicitud POST a /api/pedidos/, enviando el identificador del juego y la cantidad solicitada.

La API comprueba el stock disponible antes de registrar el pedido y obtiene el usuario directamente desde el token de autenticación.

Despliegue

El proyecto se encuentra desplegado en Render y utiliza PostgreSQL como base de datos en producción. También se configuraron variables de entorno para proteger la clave secreta, mantener desactivado el modo de depuración y controlar los dominios permitidos.

Los archivos estáticos se gestionan mediante WhiteNoise.

Archivos del proyecto

La carpeta config contiene la configuración principal de Django. La carpeta tienda contiene los modelos, vistas, formularios y funcionalidades de la aplicación. La carpeta media/juegos almacena las imágenes de los juegos y la carpeta static contiene los archivos de estilos.

El archivo db.sqlite3 corresponde a la base de datos utilizada durante el desarrollo local, mientras que requirements.txt contiene las dependencias necesarias para ejecutar el proyecto. También se incluye USO_IA.md, donde se describe cómo se utilizó la inteligencia artificial como herramienta de apoyo durante el desarrollo.
