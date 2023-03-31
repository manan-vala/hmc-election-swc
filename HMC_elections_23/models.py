from django.db import models

class Voter(models.Model):
    name=models.CharField(max_length=100,unique=True)
    username=models.CharField(max_length=100,default="user")
    rollNumber=models.CharField(max_length=10)
    # hostel
    isvoted=models.BooleanField(default=False)
    department=models.CharField(max_length=50)
    voter_image=models.ImageField(default='')
    def __str__(self):
        return self.username

# Create your models here.
