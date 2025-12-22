from django.db import models

# Create your models here.
from django.db import models
from apps.accounts.models import CustomUser

class WeightEntry(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='weight_entries')
    weight_kg = models.DecimalField(max_digits=5, decimal_places=2)
    log_date = models.DateField()
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-log_date']
        verbose_name_plural = 'Weight Entries'

    def __str__(self):
        return f"{self.user.username} - {self.weight_kg}kg on {self.log_date}"
