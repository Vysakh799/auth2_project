from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import login,authenticate

# Create your views here.

def loginuser(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect(home)
    return render(request,'account/login.html')
def register(request):
    if request.method=='POST':
        username=request.POST['username']
        email=request.POST['email']
        password=request.POST['password']
        cnf_password=request.POST['cnf_password']
        if password==cnf_password:
            data=User.objects.create_user(username=username,email=email,password=password)
            data.save()
            return redirect(login)
        else:
            print('password doesnt match')
    return render(request,'account/register.html')

def home(request):
    if request.user.is_authenticated:
        return render(request,'account/index.html',{'user': request.user})
    else:
        return redirect(login)