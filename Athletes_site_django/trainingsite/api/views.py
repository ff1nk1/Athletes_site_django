from django.contrib.admin import actions
from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import viewsets, generics
from rest_framework.decorators import action

from api.permissions import OwnerPermission
from api.serializers import AthletesSerializer
from first_block.models import Athletes, Categories


# Create your views here.

class AthletesViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = AthletesSerializer

    def get_queryset(self):
        pk = self.kwargs.get('pk',None)
        if pk:
            return Athletes.objects.filter(pk=pk)
        return Athletes.objects.all()
    @action(methods=['get'],detail=True)
    def categories(self, request,pk=None):
        cats = Categories.objects.get(pk=pk)
        return Response({'cats':cats.name})


class AthletesAPIUpdate(generics.RetrieveUpdateAPIView):
    queryset = Athletes.objects.all()
    serializer_class = AthletesSerializer
    #permission_classes = (OwnerPermission,)

