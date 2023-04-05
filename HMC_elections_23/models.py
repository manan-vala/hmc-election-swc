from django.db import models
from django.core.validators import FileExtensionValidator

HOSTEL_CHOICE = (
        ('Lohit', 'Lohit'),
        ('Bhrama', 'Bhramaputra'),
        ('Siang','Siang'),
        ('Disang','Disang'),
        ('Dihing','Dihing'),
        ('Kameng','Kameng'),
        ('Kapili','Kapili'),
        ('Manas','Manas'),
        ('Barak','Barak'),
        ('Umiam','Umiam'),
        ('Subansiri','Subansiri'),
        ('Dhansiri','Dhansiri'),
    )

class Hostel(models.Model):
    name=models.CharField(max_length=100,unique=True)
    slug = models.CharField(max_length=30, unique=True)
    def __str__(self):
        return self.name

class Position(models.Model):
    name=models.CharField(max_length=100,unique=True)
    slug = models.CharField(max_length=30, unique=True)
    short= models.CharField(max_length=30, unique=False)
    def __str__(self):
        return self.name

class Voter(models.Model):
    name=models.CharField(max_length=100,unique=True)
    email=models.CharField(max_length=100,default="email@iitg.ac.in")
    roll_no=models.CharField(max_length=10, unique=True)
    hostel = models.ForeignKey("Hostel",on_delete=models.CASCADE)
    is_voted=models.BooleanField(default=False)
    BRANCH = (
    ('01', 'CSE'),
    ('02', 'ECE'),
    ('03', 'ME'),
    ('04', 'Civil'),
    ('05', 'Design'),
    ('06', 'BSBE'),
    ('07', 'CL'),
    ('08', 'EEE'),
    ('21', 'Physics'),
    ('22', 'Chemistry'),
    ('23', 'MNC'),
    ('41', 'HSS'),
    ('51', 'Energy'),
    ('52', 'Environment'),
    ('53', 'Nano-Tech'),
    ('54', 'Rural-Tech'),
    ('55', 'Linguistics'),
	('61', 'Others'),
    )

    DEGREE = (
    ('B','B.Tech'),
    ('M','M.Tech'),
    ('P',"PhD"),
    ("Msc","MSc"),
    ("Mdes","Mdes"),
    ("Bdes","Bdes"),
    ("Dual","Dual Degree"),
    ("MA","MA"),
    ("MSR","MSR"),
    ("MBA","MBA"),
    ("Others","Others")
    )
    department=models.CharField(max_length=20, choices=BRANCH ,null=False)
    degree=models.CharField(max_length=20, choices=DEGREE ,null=False)
    voter_image=models.ImageField(upload_to='voter_images/',null=True, blank=True)

    def __str__(self):
        return self.email
    

class Agenda(models.Model):
    title= models.CharField(max_length=50,null=False)
    desc= models.CharField(max_length=200,null=False)
    def __str__(self):
        return f"{self.title}:{self.desc[0:70]}"

class Contestant(models.Model): 
    name = models.CharField(max_length=50,null=False )
    email = models.CharField(max_length=50,null=False,primary_key=True)
    post =models.ForeignKey("Position",on_delete=models.CASCADE)
    agendas=models.ManyToManyField(Agenda)
    roll_no = models.CharField(max_length=10, unique=True)
    hostel = models.ForeignKey("Hostel",on_delete=models.CASCADE)
    tagline = models.CharField(max_length=1000, blank=True, default="Technology is my Middle Name!")
    image = models.ImageField(upload_to='ContestantImage/',null=True)
    agenda_pdf = models.FileField(upload_to='agenda/',null=True,validators=[FileExtensionValidator(['pdf'])])
    def __str__(self):
        return f"{self.email}:{self.post}"

class Vote(models.Model):
    vote = models.CharField(max_length=2000)
    hostel = models.ForeignKey("Hostel",on_delete=models.CASCADE)
    def __str__(self):
        return self.vote



class Setting(models.Model):
    key= models.CharField(max_length=50,null=False)
    value=models.TextField(max_length=1000,null=False)
    def __str__(self):
        return f"{self.key}:{self.value}"
    

class Stat(models.Model):
    # contestant= models.CharField(max_length=100)
    contestant= models.ForeignKey(Contestant,on_delete=models.CASCADE)
    # position=models.ForeignKey(Position,on_delete=models.CASCADE)
    no_of_vote= models.IntegerField(default=0)
    hostel = models.ForeignKey("Hostel",on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.contestant.email}:{self.no_of_vote}"
    
class ReviewCategories(models.Model):
    name=models.CharField(max_length=50,null=False)
    positions=models.ManyToManyField(Position)
    def __str__(self):
        return f"{self.name}"
