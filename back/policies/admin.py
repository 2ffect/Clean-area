
from django.contrib import admin
from .models import (
    Policy,
    Article,
    Comment,
    Fin_Product,
    Fin_Option,
    PolicyScrap,
    ArticleScrap

)

@admin.register(Policy)
class PolicyAdmin(admin.ModelAdmin):
    list_display = ('plcyNm', 'plcyNo', 'aplyYmD', 'schoolCd', 'jobCd')
    search_fields = ('plcyNm', 'plcyKywdNm')


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'created_at', 'updated_at')
    search_fields = ('title', 'content')
    list_filter = ('created_at',)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('article', 'user', 'created_at')
    search_fields = ('content',)


@admin.register(Fin_Product)
class FinProductAdmin(admin.ModelAdmin):
    list_display = ('fin_prdt_nm', 'fin_co_nm', 'kor_co_nm')
    search_fields = ('fin_prdt_nm',)


@admin.register(Fin_Option)
class FinOptionAdmin(admin.ModelAdmin):
    list_display = ('product', 'save_trm', 'intr_rate2')
    search_fields = ('fin_co_nm',)


@admin.register(PolicyScrap)
class PolicyScrapAdmin(admin.ModelAdmin):
    list_display = ('user', 'policy', )
    search_fields = ('user__username', 'policy__plcyNm')

@admin.register(ArticleScrap)
class ArticleScrapAdmin(admin.ModelAdmin):
    list_display = ('user', 'article', )
    search_fields = ('user__username', 'article__title')
