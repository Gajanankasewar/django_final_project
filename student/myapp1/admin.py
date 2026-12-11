from django.contrib import admin

from .models import reg,emp
# Register your models here.
admin.site.register([reg,emp])