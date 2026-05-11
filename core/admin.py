from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import IncomingSMS

@admin.register(IncomingSMS)
class IncomingSMSAdmin(admin.ModelAdmin):
    list_display = ('sender', 'message', 'received_at')
