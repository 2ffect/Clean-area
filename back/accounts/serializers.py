# accounts/serializers.py
from dj_rest_auth.registration.serializers import RegisterSerializer
from rest_framework import serializers
from allauth.account.adapter import get_adapter
from .models import User

class CustomRegisterSerializer(RegisterSerializer):
    nickname = serializers.CharField(required=True)
    birthdate = serializers.DateField(required=True)
    phonenum = serializers.CharField(required=True)
    gender = serializers.ChoiceField(choices=User.GENDER_CHOICES, required=True)

    def get_cleaned_data(self):
        data =  super().get_cleaned_data()
        data['nickname'] = self.validated_data.get('nickname')
        data['birthdate'] = self.validated_data.get('birthdate')
        data['phonenum'] = self.validated_data.get('phonenum')
        data['gender'] = self.validated_data.get('gender')
        return data
    

    def save(self,request):
        
        adapter = get_adapter()
        user = adapter.new_user(request)
        # user = super().save(request)
        self.cleaned_data = self.get_cleaned_data()
        print(self.cleaned_data)
        

        user.nickname = self.cleaned_data.get('nickname')
        user.birthdate = self.cleaned_data.get('birthdate')
        user.phonenum = self.cleaned_data.get('phonenum')
        user.gender = self.cleaned_data.get('gender')
        adapter.save_user(request, user, self)
        return user