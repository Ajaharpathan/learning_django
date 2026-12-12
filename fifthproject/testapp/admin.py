from django.contrib import admin
from testapp.models import Personal

# Register your models here.

class PersonalAdmin(admin.ModelAdmin):
    list_display=("pno", "pname", "paddress")

admin.site.register(Personal,PersonalAdmin)    