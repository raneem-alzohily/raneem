from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('login', views.login, name='login'),
    path('loginn', views.register, name='register'),
    path('resume/<int:job_id>/', views.resume, name='resume'),
    path('add', views.add, name='adminHr'),
    path('sec', views.secratary, name='secratary'),
    path('adminShow', views.adminshow, name='adminShow'),
    path('employee-login/', views.employee_login, name='employeeLogin'),
    path('register-employee/', views.register_employee, name='register_employee'), 
    path('addVacancies', views.vanc, name='addVacancies'), 
    # path('job-details/', views.job_details, name='job_details'),
    path('add_vacancy/', views.add_vacancy, name='add_vacancy'),
    path('adminshow/', views.admin_show, name='admin_show'),
    path('showpage/', views.show_page, name='show_page'),
    path('vacancy/<int:job_id>/', views.job_detail, name='job_details'), 
      # الرابط لإضافة السيرة الذاتية
    path('add_resume/<int:job_id>', views.add_resume, name='add_resume'),
    # الرابط لعرض جميع السير الذاتية لوظيفة معينة
    path('job/<int:job_id>/resumes/', views.job_resumes, name='job_resumes'),
    path('job/<int:job_id>/list_resumes/', views.list_resumes, name='list_resumes'),
    path('job/<int:job_id>/resumes/', views.job_resumes, name='job_resumes'),
    path('resume/<int:resume_id>/archive/', views.archive_resume, name='archive_resume'), 
    path('archived-resumes/', views.archived_resumes, name='archived_resumes'),
]

