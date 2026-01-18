from django.contrib import admin
from .models import Project  # دا نوم باید له پورته نوم سره یو شان وي

from .models import Project, Contact

admin.site.register(Project)
admin.site.register(Contact)