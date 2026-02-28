from django.db import models


# Create your models here.
class Registration(models.Model):
    name = models.CharField(max_length=150, null=True, blank=True)
    owner_name = models.CharField(max_length=150, null=True, blank=True)
    email_id = models.EmailField(unique=True, null=True, blank=True)
    mobile_number = models.CharField(max_length=15, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    state = models.CharField(max_length=150, null=True, blank=True)
    district = models.CharField(max_length=100, null=True, blank=True)
    registration_number = models.CharField(max_length=100, null=True, blank=True)
    registration_date = models.CharField(max_length=100, null=True, blank=True)
    pincode = models.CharField(max_length=100, null=True, blank=True)
    description = models.CharField(max_length=100, null=True, blank=True)
    facilities = models.CharField(max_length=100, null=True, blank=True)
    price = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return f"{self.name} - {self.agro_tour_name}"
