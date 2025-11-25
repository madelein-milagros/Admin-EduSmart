from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.db.models import Count, Q
from datetime import datetime, timedelta
import json

from .models import User, Event, Task, Habit, AdminUser


# ==================== AUTENTICACIÓN ====================

@csrf_exempt
@require_http_methods(["POST"])
def admin_login(request):
    try:
        data = json.loads(request.body)
        email = data.get('email')
        password = data.get('password')

        admin = AdminUser.objects.filter(email=email, password=password).first()
        
        if not admin:
            return JsonResponse({'message': 'Credenciales inválidas'}, status=401)

        return JsonResponse({
            'token': f'mock-admin-token-{admin.id}',
            'user': {
                'id': admin.id,
                'nombre': admin.nombre,
                'email': admin.email,
                'rol': admin.rol
            }
        })
    except Exception as e:
        return JsonResponse({'message': str(e)}, status=500)


# ==================== DASHBOARD MÉTRICAS ====================

@require_http_methods(["GET"])
def dashboard_metrics(request):
    try:
        period = request.GET.get('period', 'semana')
        
        # Calcular fechas según período
        today = datetime.now().date()
        if period == 'semana':
            start_date = today - timedelta(days=7)
        elif period == 'mes':
            start_date = today - timedelta(days=30)
        else:  # trimestre
            start_date = today - timedelta(days=90)

        # Métricas principales
        usuarios_activos = User.objects.filter(
            last_login__gte=start_date
        ).count()

        tareas_completadas = Task.objects.filter(
            is_completed=True
        ).count()

        # Simulación de mensajes chatbot (puedes agregar tabla real después)
        mensajes_chatbot = 789

        eventos_creados = Event.objects.filter(
            fecha__gte=start_date
        ).count()

        # Actividad semanal (últimos 7 días)
        weekly_data = []
        for i in range(7):
            day = today - timedelta(days=6-i)
            count = Task.objects.filter(
                is_completed=True,
                due_date=day
            ).count()
            weekly_data.append({
                'day': ['L', 'M', 'M', 'J', 'V', 'S', 'D'][day.weekday()],
                'value': count * 50  # Multiplicar para hacer más visible
            })

        # Top categorías
        top_categories = []
        categorias = Event.objects.values('categoria').annotate(
            count=Count('id')
        ).order_by('-count')[:4]
        
        total_events = Event.objects.count() or 1
        for cat in categorias:
            percentage = (cat['count'] / total_events) * 100
            top_categories.append({
                'name': cat['categoria'].capitalize(),
                'percentage': round(percentage, 1)
            })

        # Rendimiento general
        total_tasks = Task.objects.count() or 1
        completed_tasks = Task.objects.filter(is_completed=True).count()
        
        performance = {
            'tasaCompletitud': round((completed_tasks / total_tasks) * 100, 1),
            'usuariosNuevos': User.objects.filter(
                created_at__gte=start_date
            ).count(),
            'tiempoPromedio': 2.5,  # Puedes calcular esto de logs
            'satisfaccion': 4.7
        }

        return JsonResponse({
            'metrics': {
                'usuariosActivos': usuarios_activos,
                'tareasCompletadas': tareas_completadas,
                'mensajesChatbot': mensajes_chatbot,
                'eventosCreados': eventos_creados
            },
            'weeklyData': weekly_data,
            'topCategories': top_categories,
            'performance': performance
        })
    except Exception as e:
        return JsonResponse({'message': str(e)}, status=500)


# ==================== GESTIÓN DE EVENTOS ====================

@require_http_methods(["GET"])
def get_all_events(request):
    try:
        events = Event.objects.select_related('user').all().order_by('-fecha')
        
        events_data = [{
            'id': event.id,
            'titulo': event.titulo,
            'fecha': event.fecha.strftime('%Y-%m-%d'),
            'hora': event.hora.strftime('%H:%M'),
            'categoria': event.categoria,
            'prioridad': event.prioridad,
            'ubicacion': event.ubicacion,
            'profesor': event.profesor,
            'user': {
                'id': event.user.id,
                'nombre': event.user.nombre
            }
        } for event in events]
        
        return JsonResponse(events_data, safe=False)
    except Exception as e:
        return JsonResponse({'message': str(e)}, status=500)


@csrf_exempt
@require_http_methods(["POST"])
def create_event(request):
    try:
        data = json.loads(request.body)
        
        # Para admin, asignar a un usuario específico o crear sin usuario
        user_id = data.get('user_id', 1)  # Por defecto al primer usuario
        user = User.objects.get(id=user_id)
        
        event = Event.objects.create(
            titulo=data['titulo'],
            fecha=data['fecha'],
            hora=data['hora'],
            categoria=data['categoria'],
            prioridad=data.get('prioridad', 'media'),
            ubicacion=data.get('ubicacion', ''),
            profesor=data.get('profesor', ''),
            user=user
        )
        
        return JsonResponse({
            'id': event.id,
            'titulo': event.titulo,
            'message': 'Evento creado correctamente'
        }, status=201)
    except Exception as e:
        return JsonResponse({'message': str(e)}, status=500)


@csrf_exempt
@require_http_methods(["PUT"])
def update_event(request, event_id):
    try:
        data = json.loads(request.body)
        event = Event.objects.get(id=event_id)
        
        event.titulo = data.get('titulo', event.titulo)
        event.fecha = data.get('fecha', event.fecha)
        event.hora = data.get('hora', event.hora)
        event.categoria = data.get('categoria', event.categoria)
        event.prioridad = data.get('prioridad', event.prioridad)
        event.ubicacion = data.get('ubicacion', event.ubicacion)
        event.profesor = data.get('profesor', event.profesor)
        event.save()
        
        return JsonResponse({'message': 'Evento actualizado correctamente'})
    except Event.DoesNotExist:
        return JsonResponse({'message': 'Evento no encontrado'}, status=404)
    except Exception as e:
        return JsonResponse({'message': str(e)}, status=500)


@csrf_exempt
@require_http_methods(["DELETE"])
def delete_event(request, event_id):
    try:
        event = Event.objects.get(id=event_id)
        event.delete()
        return JsonResponse({'message': 'Evento eliminado correctamente'})
    except Event.DoesNotExist:
        return JsonResponse({'message': 'Evento no encontrado'}, status=404)
    except Exception as e:
        return JsonResponse({'message': str(e)}, status=500)


# ==================== EXPORTAR CSV ====================

@require_http_methods(["GET"])
def export_report(request):
    try:
        import csv
        from django.http import HttpResponse
        
        period = request.GET.get('period', 'semana')
        
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="reporte_{period}.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['Métrica', 'Valor'])
        
        # Agregar datos
        usuarios_activos = User.objects.count()
        tareas_completadas = Task.objects.filter(is_completed=True).count()
        eventos_creados = Event.objects.count()
        
        writer.writerow(['Usuarios Activos', usuarios_activos])
        writer.writerow(['Tareas Completadas', tareas_completadas])
        writer.writerow(['Eventos Creados', eventos_creados])
        
        return response
    except Exception as e:
        return JsonResponse({'message': str(e)}, status=500)