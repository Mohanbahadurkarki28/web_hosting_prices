from django.db import models

# Create your models here.
class HostingPlan(models.Model):
    provider_name = models.CharField(max_length=100)
    plan_name = models.CharField(max_length=100)
    hosting_type = models.CharField(max_length=50)
    price = models.CharField(max_length=50)
    storage = models.CharField(max_length=50)
    bandwidth = models.CharField(max_length=50)
    api_available = models.BooleanField(default=False)
    notes = models.TextField(blank=True, null=True)
    url = models.URLField(max_length=200, null=True)

    def __str__(self):
        return f"{self.provider_name} - {self.plan_name}"
