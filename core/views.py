from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import IncomingSMS

@csrf_exempt
def receive_sms_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            IncomingSMS.objects.create(
                sender=data.get('sender'),
                message=data.get('message')
            )
            return JsonResponse({"status": "success"}, status=201)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)
    return JsonResponse({"error": "Method not allowed"}, status=405)