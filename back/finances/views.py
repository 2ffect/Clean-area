from django.conf import settings
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from datetime import datetime, timedelta
import requests, pytz, certifi

from .models import DepositProduct, DepositOption, SavingProduct, SavingOption, Exchange
from .serializers import DepositProductWithOptionsSerializer, SavingProductWithOptionsSerializer, ExchangeSerializer

from django.conf import settings
# Create your views here.
