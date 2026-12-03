from django.shortcuts import render
from django.http import HttpResponse
from .models import products
from django.contrib.auth.decorators import login_required
from rest_framework.decorators import api_view
from . serializer import prdserializer
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK
 



# Create your views here.
@login_required(login_url='loginurl')
def home(request):
   if request.method == 'GET':
      prd=products.objects.all()
      return render(request,'products/home.html',{'prd':prd})

def detailpage(request,pk):
   if request.method=="GET":
      prd=products.objects.get(product_id=pk)
      return render(request,'products/detail.html',{'prd':prd})

@api_view(['GET','POST'])
def getproducts(request):
   if request.method == 'GET':
      p_obj = products.objects.all()
      s_obj = prdserializer(p_obj,many=True)
      return Response(s_obj.data,status = HTTP_200_OK)
   
   


   



   




    


