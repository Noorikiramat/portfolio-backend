from django.db import models

class Project(models.Model):  # د Project نوم باید دقیق داسې وي
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/')
    link = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
# Create your models here.
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"
    

    
    
class SocialLink(models.Model):
    PLATFORM_CHOICES = [
        ('GitHub', 'GitHub'),
        ('LinkedIn', 'LinkedIn'),
        ('Facebook', 'Facebook'),
        ('Twitter', 'Twitter'),
    ]
    platform = models.CharField(max_length=50, choices=PLATFORM_CHOICES)
    url = models.URLField()

    def __str__(self):
        return self.platform