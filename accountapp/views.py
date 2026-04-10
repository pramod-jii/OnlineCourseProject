from django.shortcuts import render, redirect 
from django.http import HttpResponse

from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required

from .models import Profile 

# Create your views here.



def signupPage(request):
    
    if request.method == 'POST':
        
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if password != password2:
            return HttpResponse("Your Password is not same..")
        else:
            myUser = User.objects.create_user(username, email, password)
            print( username ,email, password, password2)
            # myUser.save()
            
            Profile.objects.create(
                 user = myUser,
                 name = username,
                 bio = "",
                 location = "",
                 mobile_number = ''
            )
            
            return redirect('/')
        
    else:
        return render(request, 'accountapp/signupPage.html')
        



def loginPage(request):
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        MyUser = authenticate(request, username = username, password = password)
        
        if MyUser is not None:
            login(request, MyUser)
            return redirect('/dashboard/')
        else:
            return HttpResponse("Invalid username or Password...")
    return render(request, 'accountapp/loginPage.html')


def logout(request):
    auth_logout(request)
    return redirect('/login/')


@login_required(login_url='/login/')
def dashboard(request):
    
    profile = request.user.profile
    
    return render(request, 'accountapp/dashboard.html', {'profile': profile})











@login_required(login_url='/login/')
def profilePage(request):
    profile = request.user.profile

    if request.method == 'POST':
        profile.name = request.POST.get('name')
        profile.bio = request.POST.get('bio')
        profile.location = request.POST.get('location')
        profile.mobile_number = request.POST.get('mobile')

        if request.FILES.get('image'):
            profile.profile_image = request.FILES.get('image')

        profile.save()
        return redirect('/dashboard/')

    return render(request, 'accountapp/profilePage.html', {'profile': profile})
