import json
from datetime import datetime
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.core import serializers
from django.views.decorators.csrf import csrf_exempt
from .forms import BookingForm
from .models import Menu, Booking


def home(request):
    return render(request, "index.html")


def about(request):
    return render(request, "about.html")


def reservations(request):
    date = request.GET.get("date", datetime.today().date())
    bookings = Booking.objects.all()
    booking_json = serializers.serialize("json", bookings)
    return render(request, "bookings.html", {"bookings": booking_json})


def book(request):
    form = BookingForm()
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
    context = {"form": form}
    return render(request, "book.html", context)


def menu(request):
    menu_data = Menu.objects.all()
    main_data = {"menu": menu_data}
    return render(request, "menu.html", {"menu": main_data})


def display_menu_item(request, pk=None):
    if pk:
        menu_item = get_object_or_404(Menu, pk=pk)
    else:
        menu_item = ""
    return render(request, "menu_item.html", {"menu_item": menu_item})


@csrf_exempt
def bookings(request):
    if request.method == "POST":
        try:
            if request.body:
                data = json.loads(request.body.decode("utf-8"))
            else:
                data = request.POST.dict()
        except Exception:
            return JsonResponse({"error": 1, "message": "Invalid JSON"}, status=400)

        reservation_date = data.get("reservation_date")
        reservation_slot = data.get("reservation_slot")
        first_name = data.get("first_name", "")

        exist = Booking.objects.filter(
            reservation_date=reservation_date,
            reservation_slot=reservation_slot,
        ).exists()

        if not exist:
            booking = Booking(
                first_name=first_name,
                reservation_date=reservation_date,
                reservation_slot=reservation_slot,
            )
            booking.save()
            return JsonResponse({"success": 1})
        else:
            return JsonResponse({"error": 1, "message": "Time slot already booked."})

    date = request.GET.get("date", datetime.today().date())
    bookings_query = Booking.objects.filter(reservation_date=date)
    booking_json = serializers.serialize("json", bookings_query)

    return HttpResponse(booking_json, content_type="application/json")
