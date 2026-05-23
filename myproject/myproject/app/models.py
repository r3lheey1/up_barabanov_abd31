from django.db import models
from django.contrib.auth.hashers import make_password, check_password

#klienti
class Client(models.Model):
    full_name = models.CharField('ФИО', max_length=150)
    phone = models.CharField('Телефон', max_length=20)
    email = models.EmailField('Эл.почта', unique=True)
    address = models.CharField('Адрес', max_length=200, blank=True, null=True)
    password = models.CharField('Пароль', max_length=128)  # храним хеш пароля

    class Meta:
        db_table = 'clients'
        verbose_name = 'Клиент'
        verbose_name_plural = 'Клиенты'

    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    def __str__(self):
        return self.full_name

#sotrudniki
class Employee(models.Model):
    last_name = models.CharField('Фамилия', max_length=50)
    first_name = models.CharField('Имя', max_length=50)
    position = models.CharField('Должность', max_length=50)
    phone = models.CharField('Телефон', max_length=20)

    class Meta:
        db_table = 'employees'
        verbose_name = 'Сотрудник'
        verbose_name_plural = 'Сотрудники'

    def __str__(self):
        return f'{self.last_name} {self.first_name} ({self.position})'



#kategoriya uslug
class ServiceCategory(models.Model):
    name = models.CharField('Название категории', max_length=100)
    type = models.CharField('Тип', max_length=50, blank=True, null=True)
    coefficient = models.DecimalField('Коэффициент', max_digits=5, decimal_places=2, default=1.0)

    class Meta:
        db_table = 'service_categories'
        verbose_name = 'Категория услуг'
        verbose_name_plural = 'Категории услуг'

    def __str__(self):
        return f'{self.name} ({self.type})' if self.type else self.name

#uslugi

class Service(models.Model):
    name = models.CharField('Название услуги', max_length=100)
    price = models.DecimalField('Цена', max_digits=10, decimal_places=2)
    category = models.ForeignKey(ServiceCategory, on_delete=models.SET_NULL, null=True, verbose_name='Категория')

    class Meta:
        db_table = 'services'
        verbose_name = 'Услуга'
        verbose_name_plural = 'Услуги'

    def __str__(self):
        return f'{self.name} — {self.price} ₽'

#zakazi

class Order(models.Model):
    STATUS_CHOICES = [
        ('Принят', 'Принят'),
        ('В работе', 'В работе'),
        ('Выполнен', 'Выполнен'),
        ('Отменен', 'Отменен'),
    ]

    order_number = models.CharField('Номер заказа', max_length=20, unique=True)
    order_date = models.DateField('Дата заказа')
    total_cost = models.DecimalField('Стоимость', max_digits=10, decimal_places=2, default=0)
    status = models.CharField('Статус', max_length=30, choices=STATUS_CHOICES, default='Принят')
    client = models.ForeignKey(Client, on_delete=models.CASCADE, verbose_name='Клиент')
    employee = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Исполнитель')

    class Meta:
        db_table = 'orders'
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'

    def __str__(self):
        return f'Заказ №{self.order_number} — {self.client.full_name}'

#sostav zakaza

class OrderItem(models.Model):
    quantity = models.PositiveIntegerField('Количество единиц', default=1)
    price = models.DecimalField('Цена', max_digits=10, decimal_places=2)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name='Заказ')
    service = models.ForeignKey(Service, on_delete=models.CASCADE, verbose_name='Услуга')

    class Meta:
        db_table = 'order_items'
        verbose_name = 'Состав заказа'
        verbose_name_plural = 'Составы заказов'

    def __str__(self):
        return f'{self.order.order_number} — {self.service.name} x{self.quantity}'

#materiali

class Material(models.Model):
    name = models.CharField('Название материала', max_length=100)
    balance = models.DecimalField('Остаток', max_digits=10, decimal_places=3, default=0)
    price = models.DecimalField('Цена', max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'materials'
        verbose_name = 'Материал'
        verbose_name_plural = 'Материалы'

    def __str__(self):
        return f'{self.name} (остаток: {self.balance})'

#raskhod materialov

class MaterialUsage(models.Model):
    quantity = models.DecimalField('Расход', max_digits=10, decimal_places=3)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name='Заказ')
    material = models.ForeignKey(Material, on_delete=models.CASCADE, verbose_name='Материал')

    class Meta:
        db_table = 'material_usage'
        verbose_name = 'Расход материала'
        verbose_name_plural = 'Расходы материалов'

    def __str__(self):
        return f'{self.material.name}: {self.quantity} (заказ {self.order.order_number})'

#etapi

class Stage(models.Model):
    name = models.CharField('Название этапа', max_length=50)
    sequence_number = models.PositiveIntegerField('Порядковый номер')
    status = models.CharField('Статус этапа', max_length=30, default='Ожидает')

    class Meta:
        db_table = 'stages'
        verbose_name = 'Этап'
        verbose_name_plural = 'Этапы'

    def __str__(self):
        return f'{self.sequence_number}. {self.name}'

#naznachenie etapov

class StageAssignment(models.Model):
    assignment_date = models.DateField('Дата назначения', default=models.DateField(auto_now_add=True))
    stage = models.ForeignKey(Stage, on_delete=models.CASCADE, verbose_name='Этап')
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name='Заказ')
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name='Сотрудник')

    class Meta:
        db_table = 'stage_assignments'
        verbose_name = 'Назначение этапа'
        verbose_name_plural = 'Назначения этапов'

    def __str__(self):
        return f'{self.order.order_number} — {self.stage.name} ({self.employee.last_name})'