from django.db import models
from django.db import models

class IncomingSMS(models.Model):
    sender = models.CharField(max_length=25)
    message = models.TextField()
    received_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Incoming SMS"

    def __str__(self):
        return f"From {self.sender} at {self.received_at}"

# Create your models here.
