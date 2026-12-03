from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class loginn(models.Model):
    name = models.CharField(max_length=50)
    username = models.CharField(max_length=200)
    password = models.CharField(max_length=200)
   

class EmployeeAcount(models.Model):
    name=models.CharField(max_length=50)
    hot = models.CharField(max_length=200)
    password = models.CharField(max_length=200)
   
from django.db import models

class Resume(models.Model):
    vacany = models.ForeignKey('Vacancy', on_delete=models.CASCADE)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    birth_date = models.DateField(null=True, blank=True)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    experience_years = models.IntegerField(default=0)
    residence = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=[('M', 'Male'), ('F', 'Female')])
    marital_status = models.CharField(max_length=10, choices=[('single', 'Single'), ('married', 'Married')])
    diploma = models.CharField(max_length=50, choices=[('primary', 'Primary school'),('Preparatory','Preparatory school'),('High','High school'),('Professional','Professional') ,("Bachelor's","Bachelor's"), 
                                                       ('master', 'Master'), ('phd', 'PhD')])
    icdl_certificate = models.BooleanField(default=False)
    toefl_certificate = models.BooleanField(default=False)
    score = models.IntegerField(default=0) 
    is_archived = models.BooleanField(default=False)

    def archive(self):
        self.is_archived = True
        self.save()
        
    def calculate_score(self):
       
        score = 0
        diploma_levels = {
        "primary": 1,
        "preparatory": 2,
        "high": 3,
        "professional": 4,
        "bachelor": 5,
        "master": 6,
        "phd": 7
        }

        cv_diploma = self.diploma.lower()  # تأكد من أن الدبلوم في السيرة الذاتية يتم تحويله إلى أحرف صغيرة
        required_diploma = self.vacany.diploma.lower()  # تأكد من أن دبلوم الوظيفة يتم تحويله إلى أحرف صغيرة

    # نتحقق إذا كانت الدبلومات موجودة في القاموس
        cv_level = diploma_levels.get(cv_diploma)  # استخدم .get() للتأكد من وجود القيمة في القاموس
        required_level = diploma_levels.get(required_diploma)

    # إذا كانت القيم موجودة في القاموس
        if cv_level is not None and required_level is not None:
            if cv_level == required_level:
                score +=30  # إذا كانت مطابقة، أضف 10 نقاط
            elif cv_level > required_level:
                score += 35  # إذا كانت أعلى، أضف 11 نقطة
        else:
            score += 0  # أو ترك القيمة كما هي

        if self.experience_years >= self.vacany.experience:  # استخدم كائن vacancy بدلاً من الموديل العام
            score += self.experience_years

        
        # **إضافة نقاط إذا كان لديه شهادة ICDL**
        if self.icdl_certificate=='True':
            score += 10
        
        # **إضافة نقاط إذا كان لديه شهادة TOEFL**
        if self.toefl_certificate== self.vacany.english_certificate :
            score += 8
        return score

    def save(self, *args, **kwargs):
        """ قبل حفظ السيرة الذاتية، احسب قيمة الـ score """
        self.score = self.calculate_score()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - Score: {self.score}"

from django.db import models

class Vacancy(models.Model):
    VACANCY_CHOICES = [
        ('humanResource', 'Human Resources'),
        ('studentsAffairs', 'Student Affairs'),
        ('secretary', 'Secretary'),

    ]
    
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
    ]
    
    MARITAL_STATUS_CHOICES = [
        ('single', 'Single'),
        ('married', 'Married'),
    ]
    
    DIPLOMA_CHOICES = [
        ('primary', 'Primary School'),
        ('preparatory', 'Preparatory School'),
        ('high', 'High School'),
        ('professional', 'Professional'),
        ('bachelor', "Bachelor's"),
        ('master', "Master's"),
        ('phd', 'Ph.D.'),
    ]

    vacancy = models.CharField(max_length=50, choices=VACANCY_CHOICES, verbose_name="Vacancy")
    experience = models.IntegerField(verbose_name="Experience (Years)")
    residence = models.CharField(max_length=100, verbose_name="Residence")
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, verbose_name="Gender")
    marital_status = models.CharField(max_length=10, choices=MARITAL_STATUS_CHOICES, verbose_name="Marital Status")
    diploma = models.CharField(max_length=20, choices=DIPLOMA_CHOICES, verbose_name="Diploma Type")
    icdl_certificate = models.BooleanField(default=False, verbose_name="ICDL Certificate")
    english_certificate = models.BooleanField(default=False, verbose_name="TOEFL/IELTS Certificate")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created At")

    def __str__(self):
        return f"{self.get_vacancy_display()} - {self.residence}"

