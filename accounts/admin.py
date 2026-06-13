from django.contrib import admin

# Register your models here.
from .models import Account
@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ('email', 'first_name', 'last_name','username', 'date_joined', 'last_login', 'is_active')
    readonly_fields = ('password','last_login', 'date_joined')
    ordering = ('-date_joined',)
    list_display_links = ('email', 'first_name', 'last_name')
    search_fields = ('email', 'first_name', 'last_name', 'username')


