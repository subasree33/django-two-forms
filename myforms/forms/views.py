
from django.shortcuts import render

def register(request):
    if request.method == "POST":
        name = request.POST.get("name")
        department = request.POST.get("department")
        email = request.POST.get("email")
        complaint = request.POST.get("complaint")
        description = request.POST.get("description")

        details = {
            "name": name,
            "department": department,
            "email": email,
            "complaint": complaint,
            "description": description
        }

        return render(request, "forms/confirmation.html", details)

    return render(request, "forms/register.html")
