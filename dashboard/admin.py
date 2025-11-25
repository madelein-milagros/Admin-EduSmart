from django.contrib import admin
from .models import User, Event, Task, Habit, AdminUser


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'email', 'institucion', 'codigo_estudiante', 'created_at', 'last_login')
    search_fields = ('nombre', 'email', 'institucion', 'codigo_estudiante')
    list_filter = ('institucion',)


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('id', 'titulo', 'fecha', 'hora', 'categoria', 'prioridad', 'ubicacion', 'profesor', 'user')
    search_fields = ('titulo', 'categoria', 'profesor')
    list_filter = ('categoria', 'prioridad', 'fecha')


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'titulo', 'materia', 'prioridad', 'due_date', 'is_completed', 'user')
    search_fields = ('titulo', 'materia')
    list_filter = ('prioridad', 'is_completed')


@admin.register(Habit)
class HabitAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'tipo', 'meta', 'meta_tipo', 'user')
    search_fields = ('nombre', 'tipo')
    list_filter = ('tipo', 'meta_tipo')


@admin.register(AdminUser)
class AdminUserAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'email', 'rol', 'created_at')
    search_fields = ('nombre', 'email', 'rol')
    list_filter = ('rol',)
