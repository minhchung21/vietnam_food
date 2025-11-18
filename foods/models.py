from django.db import models

class Food(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    origin = models.CharField(max_length=100, blank=True)
    image = models.ImageField(upload_to='foods/', blank=True)
    likes = models.IntegerField(default=0)

    def __str__(self):
        return self.name
