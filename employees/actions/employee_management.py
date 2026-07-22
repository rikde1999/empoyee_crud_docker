"""Business logic layer: DB mutations for Employee live here, not in views/serializers."""

from ..models import Employee


class ManageEmployee:
    def create_employee(self, validated_data: dict) -> Employee:
        return Employee.objects.create(**validated_data)

    def update_employee(self, employee: Employee, validated_data: dict) -> Employee:
        for field, value in validated_data.items():
            setattr(employee, field, value)
        employee.save()
        return employee

    def delete_employee(self, employee: Employee) -> None:
        employee.delete()
