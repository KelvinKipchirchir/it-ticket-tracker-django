from django.shortcuts import get_object_or_404, redirect, render
from .forms import TicketForm
from .models import Ticket

def dashboard(request):
    status_filter = request.GET.get("status", "")
    priority_filter = request.GET.get("priority", "")
    search_query = request.GET.get("q", "")
    tickets = Ticket.objects.all()
    if status_filter:
        tickets = tickets.filter(status=status_filter)
    if priority_filter:
        tickets = tickets.filter(priority=priority_filter)
    if search_query:
        tickets = tickets.filter(title__icontains=search_query)
    context = {
        "tickets": tickets,
        "total_tickets": Ticket.objects.count(),
        "open_tickets": Ticket.objects.filter(status="Open").count(),
        "in_progress_tickets": Ticket.objects.filter(status="In Progress").count(),
        "resolved_tickets": Ticket.objects.filter(status="Resolved").count(),
        "closed_tickets": Ticket.objects.filter(status="Closed").count(),
        "status_filter": status_filter,
        "priority_filter": priority_filter,
        "search_query": search_query,
    }
    return render(request, "tickets/dashboard.html", context)

def ticket_detail(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    return render(request, "tickets/ticket_detail.html", {"ticket": ticket})

def ticket_create(request):
    if request.method == "POST":
        form = TicketForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("dashboard")
    else:
        form = TicketForm()
    return render(request, "tickets/ticket_form.html", {"form": form, "page_title": "Create Ticket"})

def ticket_update(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    if request.method == "POST":
        form = TicketForm(request.POST, instance=ticket)
        if form.is_valid():
            form.save()
            return redirect("ticket_detail", pk=ticket.pk)
    else:
        form = TicketForm(instance=ticket)
    return render(request, "tickets/ticket_form.html", {"form": form, "page_title": "Update Ticket"})

def ticket_delete(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    if request.method == "POST":
        ticket.delete()
        return redirect("dashboard")
    return render(request, "tickets/ticket_confirm_delete.html", {"ticket": ticket})
