from django.db import models


class Alert(models.Model):

    device_id = models.CharField(max_length=50)
    metric = models.CharField(max_length=50)
    value = models.FloatField()
    message = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.device_id