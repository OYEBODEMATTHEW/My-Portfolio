from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login

def signup(request):

    if request.method == 'POST':
        username = request.POST['username']
        fname= request.POST['fname']
        email = request.POST['email']
        pass1 = request.POST['pass1']
        pass2 = request.POST['pass2']
        
        if pass1 == pass2:
           if username == User.objects.filter(username = username).exists():
               messages.error(request, 'Username is taken.')
           if email == User.objects.filter(email = email).exists(): 
                messages.error(request, 'Email address is already exist, please try other email.')
                return redirect('signin')
           else:
               user= User.objects.create_user(username , email, pass1)
               user.first_name= fname
               user.pass2 = pass2
               user.save()
               messages.success(request, 'Your account has been successfully created!')
               return redirect('signin')
        else:
            return redirect('signup')
    
    return render(request, 'authentication/signup.html')


def signin(request):
    if request.method == 'POST':
        username = request.POST['username']
        pass1 = request.POST['pass1']
        user = authenticate(username=username, password=pass1)
        if user is not None:
            login(request, user)
            messages.success(request, 'You are logged in')
            return redirect('home')
        else:
            messages.error(request, 'Invalid credentials, please try again.')
            return redirect('signin')

    return render(request, 'authentication/signin.html')


def signout(request):
    return render(request, 'authentication/signin.html')
   
   