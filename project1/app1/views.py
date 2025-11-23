from django.shortcuts import render,redirect
from django.views import View
from app1.models import Employee
from django.http import HttpResponse

# Create your views here.
class HomeView(View):
    def get(self,request):
        employees=Employee.objects.all()
        return render(request,'index.html',{"employees":employees})
class RegisterView(View):
    def get(self,request):
        return render(request,"register.html")
    def post(self,request):
        name=request.POST.get("name")
        salary=request.POST.get("salary")
        designation=request.POST.get("designation")
        email=request.POST.get("email")
        phone=request.POST.get("phone")
        Employee.objects.create(name=name,salary=salary,designation=designation,email=email,phone=phone)
        return redirect("home_view")
class DeleteEmployee(View):
    def get(Self,request,**kwargs):
        emp_id=kwargs.get("id")
        employee=Employee.objects.get(id=emp_id)  #to get a unique column we use get (id=1)
        employee.delete()
        return redirect("home_view")
class UpdateEmployee(View):
    def get(self,request,**kwargs):
        emp_id=kwargs.get("id")
        employee=Employee.objects.get(id=emp_id)
        return render(request,"update.html",{"employee":employee})
    def post(self,request,**kwargs):
        employee=Employee.objects.get(id=kwargs.get("id"))
        name=request.POST.get("name")
        salary=request.POST.get("salary")
        designation=request.POST.get("designation")
        email=request.POST.get("email")
        phone=request.POST.get("phone")
        employee.name=name
        employee.salary=salary
        employee.designation=designation
        employee.email=email
        employee.phone=phone
        employee.save()  # it is necessary to give the save
        return redirect("home_view")



