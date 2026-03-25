from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AttachmentForm, CommentForm, TicketForm
from .models import Ticket


@login_required
def dashboard_view(request: HttpRequest) -> HttpResponse:
    # Resumen rapido para una vista ejecutiva del estado de tickets.
    totals = Ticket.objects.aggregate(
        total=Count("id"),
        open_count=Count("id", filter=Q(status=Ticket.Status.OPEN)),
        in_progress_count=Count("id", filter=Q(status=Ticket.Status.IN_PROGRESS)),
        resolved_count=Count("id", filter=Q(status=Ticket.Status.RESOLVED)),
        closed_count=Count("id", filter=Q(status=Ticket.Status.CLOSED)),
    )

    latest_tickets = Ticket.objects.select_related("created_by", "assigned_to")[:8]
    context = {
        "totals": totals,
        "latest_tickets": latest_tickets,
    }
    return render(request, "tickets/dashboard.html", context)


@login_required
def ticket_list_view(request: HttpRequest) -> HttpResponse:
    tickets = Ticket.objects.select_related("created_by", "assigned_to")

    status = request.GET.get("status", "")
    priority = request.GET.get("priority", "")
    query = request.GET.get("q", "").strip()

    if status:
        tickets = tickets.filter(status=status)
    if priority:
        tickets = tickets.filter(priority=priority)
    if query:
        tickets = tickets.filter(
            Q(title__icontains=query)
            | Q(description__icontains=query)
            | Q(created_by__username__icontains=query)
        )

    context = {
        "tickets": tickets,
        "status": status,
        "priority": priority,
        "query": query,
        "status_choices": Ticket.Status.choices,
        "priority_choices": Ticket.Priority.choices,
    }
    return render(request, "tickets/ticket_list.html", context)


@login_required
def ticket_detail_view(request: HttpRequest, pk: int) -> HttpResponse:
    ticket = get_object_or_404(Ticket.objects.select_related("created_by", "assigned_to"), pk=pk)

    # Los usuarios no staff no ven comentarios internos.
    comments = ticket.comments.select_related("author")
    if not request.user.is_staff:
        comments = comments.filter(is_internal=False)

    context = {
        "ticket": ticket,
        "comments": comments,
        "comment_form": CommentForm(),
        "attachment_form": AttachmentForm(),
    }
    return render(request, "tickets/ticket_detail.html", context)


@login_required
def ticket_create_view(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.created_by = request.user
            ticket.save()
            messages.success(request, "Ticket creado correctamente.")
            return redirect(ticket.get_absolute_url())
    else:
        form = TicketForm()

    return render(request, "tickets/ticket_form.html", {"form": form, "title": "Nuevo ticket"})


@login_required
def ticket_update_view(request: HttpRequest, pk: int) -> HttpResponse:
    ticket = get_object_or_404(Ticket, pk=pk)

    if request.method == "POST":
        form = TicketForm(request.POST, instance=ticket)
        if form.is_valid():
            form.save()
            messages.success(request, "Ticket actualizado correctamente.")
            return redirect(ticket.get_absolute_url())
    else:
        form = TicketForm(instance=ticket)

    return render(request, "tickets/ticket_form.html", {"form": form, "title": f"Editar ticket #{ticket.pk}"})


@login_required
def ticket_delete_view(request: HttpRequest, pk: int) -> HttpResponse:
    ticket = get_object_or_404(Ticket, pk=pk)

    if request.method == "POST":
        ticket.delete()
        messages.success(request, "Ticket eliminado.")
        return redirect("ticket-list")

    return render(request, "tickets/ticket_confirm_delete.html", {"ticket": ticket})


@login_required
def add_comment_view(request: HttpRequest, pk: int) -> HttpResponse:
    ticket = get_object_or_404(Ticket, pk=pk)

    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.ticket = ticket
            comment.author = request.user

            # Solo staff puede publicar comentarios internos.
            if not request.user.is_staff:
                comment.is_internal = False

            comment.save()
            messages.success(request, "Comentario agregado.")

    return redirect(ticket.get_absolute_url())


@login_required
def add_attachment_view(request: HttpRequest, pk: int) -> HttpResponse:
    ticket = get_object_or_404(Ticket, pk=pk)

    if request.method == "POST":
        form = AttachmentForm(request.POST, request.FILES)
        if form.is_valid():
            attachment = form.save(commit=False)
            attachment.ticket = ticket
            attachment.uploaded_by = request.user
            attachment.save()
            messages.success(request, "Adjunto cargado correctamente.")

    return redirect(ticket.get_absolute_url())
