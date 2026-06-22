from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Employee
from django.shortcuts import render, redirect, get_object_or_404


def index(request):
    employees = Employee.objects.all()
    return render(request, 'index.html', {'employees': employees})


def add_employee(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        emp_id = request.POST.get('emp_id')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        department = request.POST.get('department')
        role = request.POST.get('role')
        salary = request.POST.get('salary')

        Employee.objects.create(
            first_name=first_name,
            last_name=last_name,
            emp_id=emp_id,
            email=email,
            phone=phone,
            department=department,
            role=role,
            salary=salary
        )

        return redirect('/')

    return render(request, 'add_employee.html')


def delete_employee(request, id):
    emp = Employee.objects.get(id=id)
    emp.delete()
    return redirect('/')


def update_employee(request, id):
    emp = Employee.objects.get(id=id)

    if request.method == "POST":
        emp.first_name = request.POST.get('first_name')
        emp.last_name = request.POST.get('last_name')
        emp.email = request.POST.get('email')
        emp.department = request.POST.get('department')
        emp.role = request.POST.get('role')
        emp.salary = request.POST.get('salary')

        emp.save()
        return redirect('/')

    return render(request, 'update_employee.html', {'emp': emp})

def index(request):
    query = request.GET.get('search')

    if query:
        employees = Employee.objects.filter(first_name__icontains=query) | \
                    Employee.objects.filter(last_name__icontains=query) | \
                    Employee.objects.filter(department__icontains=query)
    else:
        employees = Employee.objects.all()

    return render(request, 'index.html', {'employees': employees})

@login_required
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employee_list.html', {'employees': employees})

@login_required
def add_employee(request):
    ...


@login_required
def delete_employee(request, id):
    ...


@login_required
def add_employee(request):
    if request.method == "POST":
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        email = request.POST['email']
        phone = request.POST['phone']
        department = request.POST['department']
        role = request.POST['role']
        salary = request.POST['salary']

        Employee.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone,
            department=department,
            role=role,
            salary=salary
        )

        return redirect('/')

    # ✅ THIS LINE WAS MISSING
    return render(request, 'add_employee.html')

@login_required
def update_employee(request, id):
    emp = get_object_or_404(Employee, id=id)

    if request.method == "POST":
        emp.first_name = request.POST['first_name']
        emp.last_name = request.POST['last_name']
        emp.email = request.POST['email']
        emp.phone = request.POST['phone']
        emp.department = request.POST['department']
        emp.role = request.POST['role']
        emp.salary = request.POST['salary']

        emp.save()
        return redirect('/')

    return render(request, 'update_employee.html', {'emp': emp})

@login_required
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employee_list.html', {'employees': employees})

def home(request):
    employees = Employee.objects.all()
    return render(request, 'home.html', {'employees': employees})