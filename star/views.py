from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.contrib import messages
from django.urls import reverse
from .models import loginn
from django.utils.datastructures import MultiValueDictKeyError
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.hashers import make_password
from .forms import ResumeForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import check_password
from .models import EmployeeAcount 
from django.contrib.auth.hashers import make_password
import re  # للتحقق من صحة البريد الإلكتروني
# Create your views here.

def index (request):
    return render (request , 'pages/index.html') 
 
def register(request):
    return render(request,'pages/login.html')
def resume(request, job_id):
    return render(request,'pages/resume.html', {'job_id':job_id})
def add(request):
    return render(request,'pages/adminSecretary.html')

# def showpage(request):
#     return render (request,'pages/showpage.html')

def secratary(request):
    return render(request, 'pages/secratary.html')  

def adminshow(request):
    return render(request,'pages/adminShow.html')

def employee_login(request):
    
    return render(request, 'pages/employeeLogin.html')

def vanc(request):
    return render(request,'pages/addVacancies.html')


# def job_details(request):
#     return render(request, 'jobDetails.html')

def register(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if confirm_password == password:
            if loginn.objects.filter(username=username).exists():
                messages.error(request, 'Email address is already taken. Please choose a different one.')
            else:
                encrypted_password = make_password(password)  # تشفير كلمة المرور
                user = loginn(name=full_name, username=username, password=encrypted_password)
                user.save()

                messages.success(request, 'Your account has been created successfully!')
                return redirect('login')
        else:
            messages.error(request, 'The passwords do not match. Please try again.')

    return render(request, 'pages/login.html')


def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        try:
            user = loginn.objects.get(username=username, password=password)
        except loginn.DoesNotExist:
            user = None
        
        if user is not None:
            request.session['user_id'] = user.id
            print(user.id)
            request.session['user_logged_in'] = True
            return redirect(reverse('show_page'))
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'pages/login.html')


def register_employee(request):
    if request.method == 'POST':
        # استخراج البيانات من النموذج
        name = request.POST.get('name')
        email = request.POST.get('hot')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm')

        # التحقق من صحة البيانات
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            messages.error(request, 'Please enter a valid email address.')
            return render(request, 'pages/employeeLogin.html')

        if password != confirm_password:
            messages.error(request, 'The passwords do not match. Please try again.')
            return render(request, 'pages/employeeLogin.html')

        if len(password) < 8:
            messages.error(request, 'Password must be at least 8 characters long.')
            return render(request, 'pages/employeeLogin.html')

        # التحقق إذا كان البريد الإلكتروني مسجلاً بالفعل
        if EmployeeAcount.objects.filter(hot=email).exists():
            messages.error(request, 'Email address is already taken. Please choose a different one.')
            return render(request, 'pages/employeeLogin.html')

        # إنشاء الحساب الجديد
        encrypted_password = make_password(password)  # تشفير كلمة المرور
        user = EmployeeAcount(name=name, hot=email, password=encrypted_password)
        user.save()

        messages.success(request, 'Your account has been created successfully!')
        return redirect('employeeLogin')  # تأكد من أن اسم الرابط صحيح

    # إذا كان الطلب GET، اعرض صفحة التسجيل
    return render(request, 'pages/employeeLogin.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import check_password

def employee_login(request):
    if request.method == 'POST':
        email = request.POST.get('hot')
        password = request.POST.get('password')

        try:
            # التحقق من وجود المستخدم
            hr_user = EmployeeAcount.objects.get(hot=email)


            # التحقق من كلمة المرور
            if check_password(password, hr_user.password):
                # تسجيل الدخول الناجح
                request.session['hr_id'] = hr_user.id
                request.session['hr_name'] = hr_user.name
                messages.success(request, f'Welcome {hr_user.name}!')
                return redirect('admin_show')  # إعادة توجيه إلى لوحة التحكم
            else:
                messages.error(request, 'Invalid password. Please try again.')
        except EmployeeAcount.DoesNotExist:
            messages.error(request, 'Account not found. Please check your email.')

    return render(request, 'pages/employeeLogin.html')

from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import Vacancy, Resume
from .forms import ResumeForm

from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from .models import Resume, Vacancy

def add_resume(request, job_id):
    job = get_object_or_404(Vacancy, id=job_id)

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        birth_date = request.POST.get('birth_date')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        experience_years = int(request.POST.get('experience_years', 0))
        residence = request.POST.get('residence')
        gender = request.POST.get('gender')
        marital_status = request.POST.get('marital_status')
        diploma = request.POST.get('diploma')
        icdl_certificate = request.POST.get('icdl_certificate') 
        toefl_certificate = request.POST.get('toefl_certificate') 

        if not first_name or not last_name or not phone or not email:
            return JsonResponse({'success': False, 'message': 'الرجاء ملء الحقول الأساسية!'})

        resume = Resume(
            vacany=job,
            first_name=first_name,
            last_name=last_name,
            birth_date=birth_date,
            phone=phone,
            email=email,
            experience_years=experience_years,
            residence=residence,
            gender=gender,
            marital_status=marital_status,
            diploma=diploma,
            icdl_certificate=icdl_certificate,
            toefl_certificate=toefl_certificate
        )

        resume.save()  # ✅ عند حفظ السيرة الذاتية، يتم احتساب الـ score تلقائيًا
        
        #return JsonResponse({'success': True, 'message': 'تم إضافة السيرة الذاتية بنجاح!'})

    return render(request, 'pages/resume.html', {'job_id': job.id})

from django.http import JsonResponse
from django.shortcuts import render
from .models import Vacancy

def add_vacancy(request):
    if request.method == 'POST':
        # الحصول على الحقول من النموذج
        vacancy_name = request.POST.get('vacancy')  # اسم الوظيفة
        experience = request.POST.get('experience')  # عدد سنوات الخبرة المطلوبة
        residence = request.POST.get('residence')  # مكان الإقامة
        gender = request.POST.get('gender')  # الجنس المطلوب
        marital_status = request.POST.get('marital_status')  # الحالة الاجتماعية
        diploma = request.POST.get('diploma')  # نوع الشهادة المطلوبة
        icdl_certificate = request.POST.get('icdl_certificate')  # شهادة ICDL (إن وجدت)
        english_certificate = request.POST.get('english_certificate')  # شهادة اللغة الإنجليزية (إن وجدت)

        # التحقق من أن جميع الحقول الأساسية ليست فارغة
        if not vacancy_name or not experience or not residence or not gender or not marital_status or not diploma:
            return JsonResponse({'success': False, 'message': 'جميع الحقول المطلوبة يجب ملؤها'})

        # التحقق من شهادة ICDL و English Certificate وتحويل القيم إلى بوليانية
        icdl_certificate = True if icdl_certificate and icdl_certificate.lower() == "yes" else False
        english_certificate = True if english_certificate and english_certificate.lower() == "yes" else False

        # إنشاء كائن وظيفة وحفظه في قاعدة البيانات
        job = Vacancy(
            vacancy=vacancy_name,
            experience=experience,
            residence=residence,
            gender=gender,
            marital_status=marital_status,
            diploma=diploma,
            icdl_certificate=icdl_certificate,
            english_certificate=english_certificate
        )
        job.save()

        # إعادة استجابة تفيد بنجاح العملية
        return JsonResponse({'success': True, 'message': 'تمت إضافة الوظيفة بنجاح!'})

    # في حالة طلب GET (عند زيارة الصفحة لأول مرة أو إعادة تحميل الصفحة)
    return render(request, 'pages/adminShow.html')

# عرض الوظائف في صفحة الموظف
def admin_show(request):
    jobs = Vacancy.objects.all()  # جلب جميع الوظائف
    print(jobs)
    return render(request, 'pages/adminShow.html', {'jobs': jobs})

# عرض الوظائف كأزرار في صفحة العميل
def show_page(request):
    jobs =Vacancy.objects.all()
    print(jobs)
    return render(request, 'pages/showpage.html', {'jobs': jobs})

def job_detail(request, job_id):
    job = get_object_or_404(Vacancy, id=job_id)
    return render(request, 'pages/job_details.html', {'job': job})


def job_resumes(request, job_id):
    job = get_object_or_404(Vacancy, id=job_id)
    resumes = Resume.objects.filter(vacany=job, is_archived=False).order_by('-score')  # ✅ ترتيب من الأعلى للأدنى وإخفاء المؤرشفة
    return render(request, 'pages/job_resumes.html', {'job': job, 'resumes': resumes})

def list_resumes(request, job_id):
    job = Vacancy.objects.get(id=job_id)  # جلب الوظيفة
    resumes = Resume.objects.filter(vacany=job)   # تصحيح اسم الحقل
    return render(request, 'pages/list_resumes.html', {'job': job, 'resumes': resumes})



def archive_resume(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id)
    resume.is_archived = True
    resume.save()
    return redirect('job_resumes', job_id=resume.vacany.id)  # ✅ إعادة توجيه للصفحة بعد الأرشفة

def archived_resumes(request):
    archived_resumes = Resume.objects.filter(is_archived=True)  # ✅ إحضار المؤرشفين فقط
    return render(request, 'pages/archived_resumes.html', {'resumes': archived_resumes})