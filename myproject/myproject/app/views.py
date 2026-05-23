from django.shortcuts import render, redirect
from django.contrib.auth.hashers import check_password
from django.db import models
from .models import Client, Employee, Service, Order


def auth_required(view_func):
    #проверка авторизации

    def wrapper(request, *args, **kwargs):
        if not request.session.get('client_id'):
            return redirect('login')
        return view_func(request, *args, **kwargs)

    return wrapper


def login_view(request):
    #Страница входа
    error = None
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            client = Client.objects.get(email=email)
            if client.check_password(password):
                request.session['client_id'] = client.id
                request.session['client_name'] = client.full_name
                return redirect('index')
            else:
                error = 'Неверный пароль'
        except Client.DoesNotExist:
            error = 'Пользователь с таким email не найден'
    return render(request, 'app/index.html', {'page': 'login', 'error': error})


def register_view(request):
    #Страница регистрации
    error = None
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        address = request.POST.get('address')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')

        if password != password_confirm:
            error = 'Пароли не совпадают'
        elif Client.objects.filter(email=email).exists():
            error = 'Пользователь с таким email уже существует'
        else:
            client = Client(
                full_name=full_name,
                phone=phone,
                email=email,
                address=address
            )
            client.set_password(password)
            client.save()
            return redirect('login')
    return render(request, 'app/index.html', {'page': 'register', 'error': error})


def logout_view(request):
    #Выход из системы
    request.session.flush()
    return redirect('login')


@auth_required
def index(request):
    #Главная страница
    clients = Client.objects.all()
    employees = Employee.objects.all()
    services = Service.objects.all()
    orders = Order.objects.select_related('client').all()

    context = {
        'page': 'index',
        'clients': clients,
        'employees': employees,
        'services': services,
        'orders': orders,
        'client_name': request.session.get('client_name'),
    }
    return render(request, 'app/index.html', context)


@auth_required
def clients_list(request):
    #Страница со списком клиентов
    search_query = request.GET.get('search', '')
    clients = Client.objects.all()

    if search_query:
        clients = clients.filter(
            models.Q(full_name__icontains=search_query) |
            models.Q(phone__icontains=search_query) |
            models.Q(email__icontains=search_query)
        )

    context = {
        'page': 'clients',
        'clients': clients,
        'search_query': search_query,
        'client_name': request.session.get('client_name'),
    }
    return render(request, 'app/index.html', context)

#sad
@auth_required
def orders_list(request):
    #Страница со списком заказов
    orders = Order.objects.select_related('client').all()

    context = {
        'page': 'orders',
        'orders': orders,
        'client_name': request.session.get('client_name'),
    }
    return render(request, 'app/index.html', context)