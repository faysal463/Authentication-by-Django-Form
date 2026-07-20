from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User



# Create your views here.
def user_register(request):
    if request.method=='POST':
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confPassword=request.POST.get('confPassword')

        if password==confPassword:
            User.objects.create_user(
                username=username,
                email=email,
                password=password,

            )
            return redirect('login')
        else:
            print("Password Dose NOT match")




    return  render (request,'register.html')



def user_login(request):
     if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')

        user=authenticate(request,username=username,password=password)
        if user:
            login(request,user)
            return redirect('home')
        else:
            print("Invalid User")

     return render(request,'login.html')
@login_required




def home_page(request):
    return render(request, "home.html")



def logout_page(request):
    logout(request)

    return redirect('login')


