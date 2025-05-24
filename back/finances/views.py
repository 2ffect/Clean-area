from django.shortcuts import render

from django.conf import settings
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
import requests

from .models import DepositProduct, DepositOption, SavingProduct, SavingOption
from .serializers import DepositProductWithOptionsSerializer, SavingProductWithOptionsSerializer

# Create your views here.

FINANCE_API_KEY = settings.FINANCE_API_KEY
DEPOSIT_URL = 'http://finlife.fss.or.kr/finlifeapi/depositProductsSearch.json'
SAVING_URL = 'http://finlife.fss.or.kr/finlifeapi/savingProductsSearch.json'

# 예금 저장
@api_view(['GET'])
def save_deposit_data(request):
    params = {
        'auth': FINANCE_API_KEY,
        'topFinGrpNo': '020000',
        'pageNo': 1
    }
    response = requests.get(DEPOSIT_URL, params=params).json()
    base_list = response['result']['baseList']
    option_list = response['result']['optionList']

    for item in base_list:
        if DepositProduct.objects.filter(fin_prdt_cd=item['fin_prdt_cd']).exists():
            continue
        DepositProduct.objects.create(
            fin_prdt_cd=item['fin_prdt_cd'],
            fin_prdt_nm=item['fin_prdt_nm'],
            fin_co_no=item['fin_co_no'],
            kor_co_nm=item['kor_co_nm'],
        )

    for opt in option_list:
        try:
            product = DepositProduct.objects.get(fin_prdt_cd=opt['fin_prdt_cd'])
            DepositOption.objects.create(
                deposit_product=product,
                fin_prdt_cd=opt['fin_prdt_cd'],
                fin_co_no=opt['fin_co_no'],
                save_trm=int(opt['save_trm']),
                intr_rate2=float(opt['intr_rate2']) if opt.get('intr_rate2') else -1
            )
        except DepositProduct.DoesNotExist:
            continue

    return Response({'message': '정기예금 데이터 저장 완료'}, status=status.HTTP_200_OK)


# 적금 저장
@api_view(['GET'])
def save_saving_data(request):
    params = {
        'auth': FINANCE_API_KEY,
        'topFinGrpNo': '020000',
        'pageNo': 1
    }
    response = requests.get(SAVING_URL, params=params).json()
    base_list = response['result']['baseList']
    option_list = response['result']['optionList']

    for item in base_list:
        if SavingProduct.objects.filter(fin_prdt_cd=item['fin_prdt_cd']).exists():
            continue
        SavingProduct.objects.create(
            fin_prdt_cd=item['fin_prdt_cd'],
            fin_prdt_nm=item['fin_prdt_nm'],
            fin_co_no=item['fin_co_no'],
            kor_co_nm=item['kor_co_nm'],
        )

    for opt in option_list:
        try:
            product = SavingProduct.objects.get(fin_prdt_cd=opt['fin_prdt_cd'])
            SavingOption.objects.create(
                saving_product=product,
                fin_prdt_cd=opt['fin_prdt_cd'],
                fin_co_no=opt['fin_co_no'],
                rsrv_type=opt.get('rsrv_type', ''),
                rsrv_type_nm=opt.get('rsrv_type_nm', ''),
                save_trm=int(opt['save_trm']),
                intr_rate2=float(opt['intr_rate2']) if opt.get('intr_rate2') else -1
            )
        except SavingProduct.DoesNotExist:
            continue

    return Response({'message': '정기적금 데이터 저장 완료'}, status=status.HTTP_200_OK)


# 예금 데이터 가져오기 (상품명 + 옵션)
@api_view(['GET'])
def deposit_products(request):
    products = DepositProduct.objects.all()
    serializer = DepositProductWithOptionsSerializer(products, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

# 적금 데이터 가져오기 (상품명 + 옵션)
@api_view(['GET'])
def saving_products(request):
    products = SavingProduct.objects.all()
    serializer = SavingProductWithOptionsSerializer(products, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)