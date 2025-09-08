from django.db import models
from django.contrib.auth.models import user

class task(models.model):
    STATUS_CHOICES = (
     ('pending', 'pending'),
     ('in progress', 'in progress'),
     ('completed', 'completed'),
         
     )
    
    PRIORITY_CHOICES = (
        ('low', 'low'),
        ('medium', 'medium'),
        ('high', 'high'),
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    due_date= models.DateTimeField(null=True)
    status= models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    priority= models.CharField(max_length=20, priority=PRIORITY_CHOICES, default='medium')
    owner= models.ForeignKey(user, on_delete=models.CASCADE, related_name='owned tasks')
    assign_to= models.ForeignKey(user, models.SET_NULL, null=True related_name='assigned tasks')
    
def _str_(self):
    return self.title

class meta:
    ordering = ('due_date', 'priority')
    
    