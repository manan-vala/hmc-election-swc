from django import forms
from captcha.fields import ReCaptchaField

class FormWithCaptcha(forms.Form):
    captcha = ReCaptchaField()

class FileUploadForm(forms.Form):
    file = forms.FileField()

class EnterPrivateKey(forms.Form):
    priv_key=forms.CharField()
