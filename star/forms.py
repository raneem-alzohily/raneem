from django import forms
from .models import Resume

class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = [
            'first_name', 'last_name', 'birth_date', 'phone', 'email',
            'experience_years', 'residence', 'gender', 'marital_status',
            'diploma', 'icdl_certificate', 'toefl_certificate'
        ]
        widgets = {
            'residence': forms.Select(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'marital_status': forms.Select(attrs={'class': 'form-control'}),
            'diploma': forms.Select(attrs={'class': 'form-control'}),
            'icdl_certificate': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'toefl_certificate': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super(ResumeForm, self).__init__(*args, **kwargs)

        # إذا كان هناك مستخدم، نبحث عن آخر بياناته المحفوظة
        if user:
            try:
                existing_resume = Resume.objects.filter(email=user.email).order_by('-id').first()
                if existing_resume:
                    for field in self.fields:
                        self.fields[field].initial = getattr(existing_resume, field, None)
            except Resume.DoesNotExist:
                pass


from django import forms
from .models import Vacancy
class VacancyForm(forms.ModelForm):
    class Meta:
        model = Vacancy
        fields = ['vacancy', 'experience', 'residence', 'gender', 'marital_status', 'diploma', 'icdl_certificate', 'english_certificate']
        widgets = {
            'experience': forms.NumberInput(attrs={'placeholder': 'Enter required experience in years'}),
        }
