from django.db import models

# Create your models here.

class User(models.Model):
    nombre = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    institucion = models.CharField(max_length=255, null=True, blank=True)
    codigo_estudiante = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    last_login = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'users'
        managed = False  # No dejar que Django cree/modifique esta tabla

    def __str__(self):
        return self.nombre


class Event(models.Model):
    titulo = models.CharField(max_length=255)
    fecha = models.DateField()
    hora = models.TimeField()
    categoria = models.CharField(max_length=50)
    prioridad = models.CharField(max_length=50, null=True, blank=True)
    ubicacion = models.CharField(max_length=255, null=True, blank=True)
    profesor = models.CharField(max_length=255, null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='user_id')

    class Meta:
        db_table = 'events'
        managed = False

    def __str__(self):
        return self.titulo


class Task(models.Model):
    titulo = models.CharField(max_length=255)
    materia = models.CharField(max_length=255, null=True, blank=True)
    prioridad = models.CharField(max_length=50)
    due_date = models.DateField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='user_id')

    class Meta:
        db_table = 'tasks'
        managed = False

    def __str__(self):
        return self.titulo


class Habit(models.Model):
    nombre = models.CharField(max_length=255)
    tipo = models.CharField(max_length=100, null=True, blank=True)
    meta = models.FloatField()
    meta_tipo = models.CharField(max_length=50, null=True, blank=True)
    progreso_log = models.TextField(null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='user_id')

    class Meta:
        db_table = 'habits'
        managed = False

    def __str__(self):
        return self.nombre


class AdminUser(models.Model):
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    nombre = models.CharField(max_length=255)
    rol = models.CharField(max_length=50, default='ADMIN')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'admin_users'
        managed = False

    def __str__(self):
        return self.nombre