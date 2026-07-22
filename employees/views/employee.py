from django.http import Http404, JsonResponse
from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from employees.actions.employee_management import ManageEmployee
from employees.models import Employee
from employees.serializers import EmployeeSerializer


def healthz(request):
    return JsonResponse({"status": "ok"})


def index(request):
    return render(request, "employees/index.html")


class EmployeeListCreateView(APIView):

    def get(self, request):
        employees = Employee.objects.all().order_by("-created_at")
        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = EmployeeSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        # serializer.save() -> EmployeeSerializer.create() -> ManageEmployee.create_employee()
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class EmployeeDetailView(APIView):

    def get_object(self, pk):
        try:
            return Employee.objects.get(pk=pk)
        except Employee.DoesNotExist:
            raise Http404(f"Employee {pk} does not exist")

    def get(self, request, pk):
        employee = self.get_object(pk)
        return Response(EmployeeSerializer(employee).data)

    def put(self, request, pk):
        employee = self.get_object(pk)
        serializer = EmployeeSerializer(employee, data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        # serializer.save() -> EmployeeSerializer.update() -> ManageEmployee.update_employee()
        serializer.save()
        return Response(serializer.data)

    def patch(self, request, pk):
        employee = self.get_object(pk)
        serializer = EmployeeSerializer(employee, data=request.data, partial=True)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        employee = self.get_object(pk)
        # Business logic (the delete itself) delegated to the Action class.
        ManageEmployee().delete_employee(employee)
        return Response(status=status.HTTP_204_NO_CONTENT)
