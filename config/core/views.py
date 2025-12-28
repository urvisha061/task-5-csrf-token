from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
from django.shortcuts import render
from .models import Student

def form_page(request):
    return render(request, "form.html")

@csrf_exempt
def save_student(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")

        Student.objects.create(
            name=name,
            email=email
        )
        return HttpResponse("Data saved successfully")

    return HttpResponse("Please submit the form")
