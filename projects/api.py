from rest_framework import permissions, viewsets, routers
from .models import Project
from .serializers import ProjectSerializers

class ProjectViewSet(viewsets.ModelViewSet):

    queryset = Project.objects.all()
    serializer_class = ProjectSerializers
    permission_classes = [permissions.AllowAny]


