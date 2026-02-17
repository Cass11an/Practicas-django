from django.db import models

#models: comunicacion con la base de datos, es la representacion de una tabla en la base de datos, cada clase es una tabla, cada atributo es una columna, cada instancia es un registro

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True) #es un timestamp que se genera automaticamente cuando se crea la tarea

    def __str__(self):
        return f"{self.title} - {self.description} - {self.completed}"
    