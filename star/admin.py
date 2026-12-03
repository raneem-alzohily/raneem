from django.contrib import admin
from .models import loginn
from .models import Resume
from .models import EmployeeAcount

admin.site.register(loginn)
admin.site.register(EmployeeAcount)


class ResumeAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'phone', 'residence', 'diploma')
    list_filter = ('residence', 'gender', 'marital_status', 'diploma')
    search_fields = ('first_name', 'last_name', 'email', 'phone')
    ordering = ('last_name', 'first_name')

# تسجيل النموذج في لوحة الإدارة
admin.site.register(Resume, ResumeAdmin)

from django.contrib import admin
from .models import Vacancy

@admin.register(Vacancy)
class VacancyAdmin(admin.ModelAdmin):
    list_display = ['vacancy', 'residence', 'experience', 'gender', 'diploma', 'created_at']
    search_fields = ['vacancy', 'residence']
    list_filter = ['created_at', 'vacancy', 'gender']