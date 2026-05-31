from rest_framework import serializers

from first_block.models import Athletes


class AthletesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Athletes
        fields = ('id','fio','context','cat','photo')