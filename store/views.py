from django.shortcuts import render,get_object_or_404,redirect
from .models import Product,Order
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth import login
from django.contrib.auth import logout
import razorpay
from django.contrib.auth.decorators import login_required

def home(request):
    products = Product.objects.all()
    return render(request,'home.html',{'products':products})


def product_detail(request,id):

    product = get_object_or_404(Product,id=id)
    return render(request,'product_detail.html',{'product':product})


from django.contrib import messages

def register(request):

    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error( request,"Username already exists")
            return redirect('register')
        
        User.objects.create_user(username=username,email=email,password=password)
        messages.success(request,"Registration Successful")
        return redirect('login')

    return render(request,'register.html')


def user_login(request):

    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            username=username,
            password=password
        )
        if user:
            login( request,user)
            return redirect('home')

    return render(request,'login.html')



def user_logout(request):
    logout(request)
    return redirect('home')

def cart(request):
    cart = request.session.get('cart',[])
    products = Product.objects.filter(id__in=cart)
    total = 0
    for product in products:
        total += product.price
    return render(request,'cart.html',{'products':products,'total':total})

