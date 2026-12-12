from django.contrib import admin
from testapp.models import Student

# Register your models here.
# admin.site.register(Employee)


class StudentAdmin(admin.ModelAdmin):
    list_display=("id","rno", "name", "per")

admin.site.register(Student,StudentAdmin)