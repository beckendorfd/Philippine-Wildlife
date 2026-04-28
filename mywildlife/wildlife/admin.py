from django.contrib import admin
from .models import Tane

# Register your models here.

class MemberAdmin(admin.ModelAdmin):
    list_display = ("common")
    
admin.site.register(Tane)
