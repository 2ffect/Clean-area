from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    GENDER_CHOICES = [
        ('M', '남성'),
        ('F', '여성'),
    ]
    # 추가 항목
    # nickname
    # phonenum
    # birthdate
    # 성별
    nickname = models.CharField(max_length=20, unique=True) # 중복허용x
    birthdate = models.DateField()
    phonenum = models.CharField(max_length=11)  
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, )
    # 기본 항목
    # username(이름)
    # password1
    # password2
    # email