from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .models import Bus


def home(request):
    return render(request, "buses/home.html")


def bus_list(request):
    buses = Bus.objects.all().order_by("id")
    return render(request, "buses/bus_list.html", {"buses": buses})


def add_bus(request):
    if request.method == "POST":
        bus_number = request.POST.get("bus_number", "").strip()
        route = request.POST.get("route", "").strip()
        driver_name = request.POST.get("driver_name", "").strip()
        capacity = request.POST.get("capacity", "").strip()

        if not all((bus_number, route, driver_name, capacity)):
            messages.error(request, "Please fill in every field.")
            return render(request, "buses/bus_form.html", {"form_title": "Add a New Bus"})

        Bus.objects.create(
            bus_number=bus_number,
            route=route,
            driver_name=driver_name,
            capacity=capacity,
        )
        messages.success(request, "Bus added successfully.")
        return redirect("bus_list")

    return render(request, "buses/bus_form.html", {"form_title": "Add a New Bus"})


def edit_bus(request, pk):
    bus = get_object_or_404(Bus, pk=pk)
    if request.method == "POST":
        bus_number = request.POST.get("bus_number", "").strip()
        route = request.POST.get("route", "").strip()
        driver_name = request.POST.get("driver_name", "").strip()
        capacity = request.POST.get("capacity", "").strip()

        if not all((bus_number, route, driver_name, capacity)):
            messages.error(request, "Please fill in every field.")
            return render(request, "buses/bus_form.html", {
                "form_title": "Edit Bus Details",
                "bus": bus,
            })

        bus.bus_number = bus_number
        bus.route = route
        bus.driver_name = driver_name
        bus.capacity = capacity
        bus.save()
        messages.success(request, "Bus details updated successfully.")
        return redirect("bus_list")

    return render(request, "buses/bus_form.html", {
        "form_title": "Edit Bus Details",
        "bus": bus,
    })


def delete_bus(request, pk):
    bus = get_object_or_404(Bus, pk=pk)
    if request.method == "POST":
        bus.delete()
        messages.success(request, "Bus deleted successfully.")
        return redirect("bus_list")
    return render(request, "buses/bus_confirm_delete.html", {"bus": bus})
