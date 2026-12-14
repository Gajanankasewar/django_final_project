from django.contrib import admin

from .models import reg,emp,student
# Register your models here.
admin.site.register([reg,emp,student])