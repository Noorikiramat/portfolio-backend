from django.shortcuts import render
from rest_framework import viewsets
from .models import Project, SocialLink
from .serializers import ProjectSerializer, SocialLinkSerializer # دلته مې سريالايزر اضافه کړ

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer

class SocialLinkViewSet(viewsets.ModelViewSet):
    queryset = SocialLink.objects.all()
    serializer_class = SocialLinkSerializer