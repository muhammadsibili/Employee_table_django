"""
URL configuration for project1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app1 import views
from app2 import views as emp_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.HomeView.as_view(),name="home_view"),
    path('reg',views.RegisterView.as_view(),name="register_view"),
    path('delete/<int:id>',views.DeleteEmployee.as_view(),name="delete"),
    path('update/<int:id>',views.UpdateEmployee.as_view(),name="update"),
    path('emp/reg',emp_views.EmployeeRegisterView.as_view(),name="employee_form"),
    path('emp/update/<int:empid>',emp_views.EmployeeRegisterView.as_view(),name="emp_update"),
    path('model/reg',emp_views.ModelRegisterView.as_view(),name="model_reg"),
    path('model/update/<int:empid>',emp_views.ModelUpdateView.as_view(),name="model_update"),

]
