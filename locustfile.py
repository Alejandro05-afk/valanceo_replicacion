import random
from locust import HttpUser, task, between

class FormUsuario(HttpUser):
    # Simula un tiempo de espera aleatorio entre 1 y 3 segundos entre tareas
    wait_time = between(1, 3)

    @task(1)
    def ver_formulario(self):
        """Simula a un usuario cargando la página principal."""
        self.client.get("/")

    @task(2)
    def enviar_curriculum(self):
        """Simula el envío de datos POST al formulario."""
        self.client.post("/agregar", data={
            "nombre": f"Usuario Prueba {random.randint(1, 1000)}",
            "correo": f"test_{random.randint(1, 1000)}@ejemplo.com",
            "formacion": "Educación Superior en Desarrollo de Software",
            "experiencia": "2 años de experiencia desarrollando aplicaciones web utilizando Flask y Docker."
        })