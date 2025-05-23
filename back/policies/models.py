from django.db import models
from django.conf import settings

# Create your models here.
class Policy(models.Model):
    plcyNo = models.CharField(max_length=255)
    plcyNm = models.CharField(max_length=255)
    plcyKywdNm = models.CharField(max_length=255)
    plcyExplnCn = models.TextField()
    plcySprtCn = models.TextField()
    aplyYmD = models.CharField(max_length=255)
    schoolCd = models.CharField(max_length=100)
    jobCd = models.CharField(max_length=100)
    mrgSttsCd = models.CharField(max_length=100)
    zipCd = models.TextField()

    def __str__(self):
        return self.plcyNm

# User 모델에 직접 ManyToManyField를 선언하지 않기 때문에,
# 외부에서 연결할 경우 중계 테이블을 만들어서 연결 가능
class PolicyScrap(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    policy = models.ForeignKey(Policy, on_delete=models.CASCADE)