from django import forms
from django.core.validators import MinLengthValidator,MaxLengthValidator,EmailValidator
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit
from .models import Book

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

class LoginForm(forms.Form):
    username=forms.CharField(required=True)
    password=forms.CharField(widget=forms.PasswordInput,required=True)

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.helper=FormHelper()
        self.helper.form_method='post'
        self.helper.add_input(Submit('submit','Login',css_class='btn btn-primary'))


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

class BookUpdate(forms.ModelForm):
    class Meta:
        model=Book
        fields=['title','isbn','published_date','pages','author','categories','available_copies']
    
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.helper=FormHelper()
        self.helper.form_method='post'
        self.helper.add_input(Submit('submit','Update',css_class='btn btn-primary'))
        
class BookDelete(forms.ModelForm):
    class Meta:
        model=Book
        fields=[]
    
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.helper=FormHelper()
        self.helper.form_method='post'
        self.helper.add_input(Submit('submit','Delete',css_class='btn btn-danger'))

class BookCreate(forms.ModelForm):
    class Meta:
        model=Book
        fields=['title','isbn','published_date','pages','author','categories','available_copies']
    
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.helper=FormHelper()
        self.helper.form_method='post'
        self.helper.add_input(Submit('submit','Create',css_class='btn btn-primary'))