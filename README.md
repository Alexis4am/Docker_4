En nodo_a.py:

A quién llama: ServerProxy("http://localhost:3002") (Apunta al Nodo B)

Dónde escucha: ThreadedXMLRPCServer(("0.0.0.0", 3000))

En nodo_b.py:

A quién llama: ServerProxy("http://localhost:3004") (Apunta al Nodo C)

Dónde escucha: ThreadedXMLRPCServer(("0.0.0.0", 3002))

En nodo_c.py:

A quién llama: ServerProxy("http://localhost:3000") (Devuelve al Nodo A)

Dónde escucha: ThreadedXMLRPCServer(("0.0.0.0", 3004))

---------------------------------------------------------
Correr Proyecto SpringBoot: 
mvn spring-boot:run

Construir Imagen:

docker build -t alexis4am/examen-inventario:1.0 .

Crear Contenedor: 

docker run -d --name mi-inventario -p 8080:80 -v inventario_datos:/app/data alexis4am/examen-inventario:1.0

Push: 
docker login
docker push alexis4am/examen-inventario:1.0

Endpoints: 
http://localhost:8080/
Ejemplo de JSON: 
{"nombre":"Camisa Rota", 
"precio": 12}
