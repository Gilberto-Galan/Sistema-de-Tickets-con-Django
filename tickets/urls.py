from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard_view, name="dashboard"),
    path("tickets/", views.ticket_list_view, name="ticket-list"),
    path("tickets/new/", views.ticket_create_view, name="ticket-create"),
    path("tickets/<int:pk>/", views.ticket_detail_view, name="ticket-detail"),
    path("tickets/<int:pk>/edit/", views.ticket_update_view, name="ticket-update"),
    path("tickets/<int:pk>/delete/", views.ticket_delete_view, name="ticket-delete"),
    path("tickets/<int:pk>/comment/", views.add_comment_view, name="ticket-add-comment"),
    path("tickets/<int:pk>/attachment/", views.add_attachment_view, name="ticket-add-attachment"),
]
