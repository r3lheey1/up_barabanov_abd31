from django.contrib import admin
from .models import Client, Employee, Service, Order, ServiceCategory, Material, MaterialUsage, Stage, StageAssignment

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'phone', 'email', 'address')
    search_fields = ('full_name', 'phone', 'email')
    list_filter = ('address',)

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('id', 'last_name', 'first_name', 'position', 'phone')
    search_fields = ('last_name', 'first_name', 'position')

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price')
    search_fields = ('name',)

@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'type', 'coefficient')
    search_fields = ('name',)

@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'balance', 'price')
    search_fields = ('name',)

@admin.register(MaterialUsage)
class MaterialUsageAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'material', 'quantity')
    search_fields = ('order__order_number', 'material__name')

@admin.register(Stage)
class StageAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'sequence_number', 'status')
    search_fields = ('name',)

@admin.register(StageAssignment)
class StageAssignmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'stage', 'employee', 'assignment_date')
    search_fields = ('order__order_number', 'employee__last_name', 'stage__name')
    list_filter = ('assignment_date',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'order_number', 'order_date', 'client', 'employee', 'total_cost', 'status')
    list_filter = ('status', 'order_date', 'employee')
    search_fields = ('order_number', 'client__full_name', 'employee__last_name')
    fieldsets = (
        ('Основная информация', {
            'fields': ('order_number', 'order_date', 'status', 'total_cost')
        }),
        ('Связи', {
            'fields': ('client', 'employee')
        }),
    )