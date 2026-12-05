from django.db import models

class Techer(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    
    def __str__(self):
        return self.name
    class Meta :
        verbose_name = 'Ustozlar'
        verbose_name_plural = 'Ustoz'
        
class Class (models.Model) :
    name = models.CharField(max_length=50)
    price = models.IntegerField()
    description = models.TextField()
    teacher = models.ForeignKey(Techer, on_delete=models.CASCADE)
    
    def __str__(self) -> str:
        return self.name
    
    class Meta :
        verbose_name = 'Gruhlar'
        verbose_name_plural = 'Gruh'
