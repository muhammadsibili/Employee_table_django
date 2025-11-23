from django.shortcuts import render,redirect
from app1.models import Employee
from app2.forms import Employeeform,EmployeeModelForm
from django.views import View
from django.http import HttpResponse


# Create your views here.

class EmployeeRegisterView(View):
    def get (self,request):
        form=Employeeform()
        return render(request,'emp_register.html',{'forms':form})
    def post(self,request):
        # print(request.POST)
       form=Employeeform(request.POST)
       if form.is_valid(): 
           print(form.cleaned_data) #checking whether it is valid or not
           Employee.objects.create(**form.cleaned_data) 
           return HttpResponse("data added")
       else:
           return HttpResponse("Invalid input")
class EmployeeUpdateView(View):
    def get(self,request,**kwargs):
        emp=Employee.objects.get(id=kwargs.get("empid"))
        # if we wanted to get the data as same initial should be given:
        form=Employeeform(initial={"name":emp.name,"salary":emp.salary,"designation":emp.designation,"email":emp.email,"phone":emp.phone})
        return render(request,"emp_register.html",{'forms':form})
    def post(self,request,*args,**kwargs):
        emp=Employee.objects.get(id=kwargs.get("empid"))
        form=Employeeform(request.POST)
        if form.is_valid():
            name=form.cleaned_data.get("name")
            salary=form.cleaned_data.get("salary")
            designation=form.cleaned_data.get("designation")
            email=form.cleaned_data.get("email")
            phone=form.cleaned_data.get("phone")
            emp.name=name
            emp.salary=salary
            emp.designation=designation
            emp.email=email
            emp.phone=phone
            emp.save()
            return redirect("home_view")
        
#model form

class ModelRegisterView(View):
    def get(self,request):
        form=EmployeeModelForm()
        return render(request,'emp_register.html',{'form':form})
    def post(self,request):
        form=EmployeeModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home_view")



class ModelUpdateView(View):
    def get(self,request,**kwargs):
        emp=Employee.objects.get(id=kwargs.get("empid"))
        form=EmployeeModelForm(instance=emp)
        return render(request,'emp_register.html',{'forms':form})
    def post(self,request,**kwargs):
        emp=Employee.objects.get(id=kwargs.get("empid"))
        form=EmployeeModelForm(request.POST,instance=emp)
        if form.is_valid():
            form.save()
            return redirect("home_view")