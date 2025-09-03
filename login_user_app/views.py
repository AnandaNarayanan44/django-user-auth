from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth.models import User
# Create your views here.
def index(request):
    username=request.user.username
    context={'username':username}
    if username=='':
        return redirect('/login/')
    return render(request, 'index.html',context)    

def login_usr(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('pass')
        #print(username, password)
        user=authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('/')
        else:
            #print("user not found")
            messages.error(request, 'Invalid Credentials! Please try again')
    return render(request, 'login.html')

def logout_usr(request):
    logout(request)
    return redirect('/login/')

def register_usr(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('pass')
        email=request.POST.get('email')
        confirm_password = request.POST.get('cpass')
        if password != confirm_password:
            messages.error(request, 'Passwords do not match! Please try again')
            return redirect('/register/')
        try:
            user = User.objects.create_user(username=username, password=password,email=email)
            user.save()
            messages.success(request, 'Account created successfully! Please login.')
            return redirect('/login/')
        except:
            messages.error(request, 'Username already exists! Please try a different one.')
            return redirect('/register/')
    return render(request, 'register.html')


def forgot_password(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        usr=User.objects.filter(username=username,email=email).first()
        if usr is not None:
            messages.success(request, f'Account found for {username}. Do You Proceed to reset your password.')
            return redirect('/reset_password/'+username)
        else:
            messages.error(request, 'No account found with the provided username and email. Please try again.')
            return redirect('/forgot_password/')
    return render(request, 'forgotPass.html')

def reset_password(request,username):
    #print(username)
    if request.method == 'POST':
        password = request.POST.get('new_pass')
        confirm_password = request.POST.get('confirm_pass')
        if password != confirm_password:
            messages.error(request, 'Passwords do not match! Please try again')
            return redirect(f'/reset_password/{username}/')
        usr=User.objects.filter(username=username).first()
        if usr is not None:
            usr.set_password(password)
            usr.save()
            messages.success(request, 'Password reset successfully! Please login.')
            return redirect('/login/')
        else:
            messages.error(request, 'User not found! Please try again.')
            return redirect('/forgot_password/')
    return render(request, 'passReset.html',{"username": username})