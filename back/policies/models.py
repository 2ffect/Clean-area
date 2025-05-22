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
    
class Article(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    
class Comment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Comment by {self.user.username}'
    
class Fin_Product(models.Model):
    fin_prdt_cd = models.CharField(max_length=50)
    fin_prdt_nm = models.CharField(max_length=255)
    fin_co_nm = models.CharField(max_length=255)
    kor_co_nm = models.CharField(max_length=255)

    def __str__(self):
        return self.fin_prdt_nm

class Fin_Option(models.Model):
    product = models.ForeignKey(Fin_Product, on_delete=models.CASCADE)
    fin_prdt_cd = models.CharField(max_length=50)
    fin_co_nm = models.CharField(max_length=255)
    save_trm = models.IntegerField()
    intr_rate2 = models.FloatField()

    def __str__(self):
        return f'{self.fin_co_nm} - {self.save_trm}개월'

# User 모델에 직접 ManyToManyField를 선언하지 않기 때문에,
# 외부에서 연결할 경우 중계 테이블을 만들어서 연결 가능
class PolicyScrap(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    policy = models.ForeignKey(Policy, on_delete=models.CASCADE)
  
class ArticleScrap(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    article = models.ForeignKey(Article, on_delete=models.CASCADE)
    