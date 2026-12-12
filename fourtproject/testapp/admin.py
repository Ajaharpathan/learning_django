from django.contrib import admin
from testapp.models import Family

# Register your models here.

class FamilyAdmin(admin.ModelAdmin):
    list_display=("fno", "fname", "faddress")


admin.site.register(Family,FamilyAdmin)
