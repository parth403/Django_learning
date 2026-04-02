from django import forms
from django.core.validators import MinLengthValidator,MaxLengthValidator,EmailValidator

class Registration(forms.Form):
    first_name=forms.CharField(max_length=50)
    last_name=forms.CharField()
    email=forms.CharField(validators=[EmailValidator(message='Enter valid email')])
    city=forms.CharField()
    password=forms.CharField(widget=forms.PasswordInput())
    joining_date=forms.DateField(label='Joining_date',widget=forms.DateInput(attrs={'type':'date','class':'form-control'}))

    def clean_first_name(self):
        name_value=self.cleaned_data['first_name']
        if len(name_value)<4:
            raise forms.ValidationError('Enter more than 4 characters')
        return name_value

class Login(forms.Form):
    email=forms.EmailField(max_length=50)
    password=forms.CharField(required=True)

class Demo_form(forms.Form):
    name=forms.CharField(initial='Enter your name',help_text='Enter your legal name here')
    email=forms.EmailField()
    pin_code=forms.IntegerField()
    age=forms.FloatField()
    date_of_birth=forms.DateField()
    appointment_time=forms.TimeField()
    appointment_datetime=forms.DateTimeField()
    is_subscribed=forms.BooleanField()
    agree_terms=forms.NullBooleanField()

    gender=forms.ChoiceField(choices=[('M','Male'),('F','Female'),('O','Other')])
    interests=forms.MultipleChoiceField(choices=[('tech','Technology'),('art','Art'),('sports','Sports')])
    profile_image=forms.ImageField()
    resume=forms.FileField()
    password=forms.CharField(widget=forms.PasswordInput())
    rating=forms.IntegerField(widget=forms.NumberInput(attrs={'min':1,'max':5}))
    post_content=forms.CharField(widget=forms.Textarea(attrs={'placeholder':'Enter multiple lines'}))
