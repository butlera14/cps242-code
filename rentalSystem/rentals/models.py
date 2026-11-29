from django.db import models

# Create your models here.
# rentals/models.py

class Equipment(models.Model):
    name = models.CharField(max_length=100)
    itemID = models.CharField(max_length=6, unique=True)
    rentalPrice = models.DecimalField(max_digits=10, decimal_places=2)
    stockQuantity = models.PositiveIntegerField(default=0) # use stock to determine availability
    
    def __str__(self):
        return f"{self.name} ({self.itemID})"


class Client (models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, unique=True)

    def __str__(self):
        return f"{self.name} ({self.email})"
        
class Rental(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    equipment = models.ForeignKey(Equipment, on_delete=models.CASCADE)
    rental_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.client.name} - {self.equipment.name}"