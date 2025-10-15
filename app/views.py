from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from app import models
from app.models import TOODO
from django.contrib import messages
from django.contrib.auth import authenticate,logout
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.decorators import login_required


def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        email = request.POST['email']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('/login')  # or render with context if needed

        # Optional: You can also check if email is already used
        # if User.objects.filter(email=email).exists():
        #     messages.error(request, "Email already registered.")
        #     return redirect('/')

        my_user = User.objects.create_user(username=username, password=password, email=email)
        my_user.save()
        messages.success(request, "User created successfully!")
        return redirect('/login/')

    return render(request, 'register.html')


def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('/todopage')  # or wherever you want
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')

def todopage(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        print(title)
        obj=TOODO(title=title, user=request.user,)
        obj.save()
        user=request.user        
        res=models.TOODO.objects.filter(user=user).order_by('-date')
        return redirect('/todopage',{'res':res})
    else:
        user = request.user
        res = models.TOODO.objects.filter(user=user).order_by('-date')
        return render(request, 'todopage.html', {'res': res})
     
@login_required(login_url='/loginn')
def edit_todo(request, srno):
    if request.method == 'POST':
        title = request.POST.get('title')
        print(title)
        obj = models.TOODO.objects.get(srno=srno)
        obj.title = title
        obj.save()
        return redirect('/todopage')

    obj = models.TOODO.objects.get(srno=srno)
    return render(request, 'edit_todo.html', {'obj': obj})

def delete_todo(request, srno):
    todo = get_object_or_404(models.TOODO, srno=srno)
    todo.delete()
    return redirect('/todopage')

def signout(request):
    logout(request)
    return redirect('/loginn')