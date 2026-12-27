from django.http import JsonResponse

def backend_status(request):
    return JsonResponse({
        "message": "Backend is running",
        "method": request.method,
        "status": "success"
    })
