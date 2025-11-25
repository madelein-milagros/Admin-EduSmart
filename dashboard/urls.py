from django.urls import path
from . import views

urlpatterns = [
    # Autenticación
    path('admin/login', views.admin_login, name='admin_login'),
    
    # Dashboard métricas
    path('admin/dashboard', views.dashboard_metrics, name='dashboard_metrics'),
    path('admin/export', views.export_report, name='export_report'),
    
    # Gestión de eventos
    path('admin/events', views.get_all_events, name='get_all_events'),
    path('admin/events/create', views.create_event, name='create_event'),
    path('admin/events/<int:event_id>', views.update_event, name='update_event'),
    path('admin/events/<int:event_id>/delete', views.delete_event, name='delete_event'),
]