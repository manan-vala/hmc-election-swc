from django import forms
from captcha.fields import ReCaptchaField
<<<<<<< Updated upstream
from captcha.widgets import ReCaptchaV2Checkbox

class FormWithCaptcha(forms.Form):
  captcha = ReCaptchaField(widget=ReCaptchaV2Checkbox)
=======

class FormWithCaptcha(forms.Form):
    captcha = ReCaptchaField()
>>>>>>> Stashed changes
