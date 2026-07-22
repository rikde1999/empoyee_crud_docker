from rest_framework import serializers

from ..actions.employee_management import ManageEmployee
from ..models import Employee


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = "__all__"

    def create(self, validated_data):
        # DB mutation delegated to the Action class, not done here.
        return ManageEmployee().create_employee(validated_data)

    def update(self, instance, validated_data):
        return ManageEmployee().update_employee(instance, validated_data)
