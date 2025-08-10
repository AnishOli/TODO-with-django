import re
from django.shortcuts import render,redirect

from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.hashers import check_password
from todo_app import models
from todo_app.models import TODO
from django.contrib.auth.decorators import login_required
# Create your views here.
def signup(request):
    if request.method == 'POST':
        data=request.POST
        username = data.get('username')
        firstName = data.get('firstName')
        lastName = data.get('lastName')
        email = data.get('email')
        phone = data.get('phone')
        pass1 = data.get('pass1')
        pass2 = data.get('pass2')
        terms = data.get('terms')

        # print(f"DEBUG: username={username}, firstName={firstName},lastName= {lastName}, email={email}, phone={phone}, terms={terms}")
        # print(f"DEBUG: pass1={pass1}, pass2={pass2}")

        if not all ([username,firstName,lastName,email,pass1,phone,pass2]):
            messages.error(request,"Donot leave empty")
            return render(request, 'todo_app/signup.html')
        if not terms:
            messages.error(request,"You must agree to the terms")
            return render(request,"todo_app/signup.html")
        if User.objects.filter(username= username).exists():
            messages.error(request,"Username already exists")
            return render(request,"todo_app/signup.html")
        if User.objects.filter(email= email).exists():
            messages.error(request,"Email already exists")
            return render(request,"todo_app/signup.html")
        if pass1!=pass2:
            messages.error(request,"Password doesnot match")
            return render(request,"todo_app/signup.html")
        if len(pass1)<8:
            messages.error(request,"Password should be more that 8 words ")
            return render(request,"todo_app/signup.html")
        
        if not re.search(r'[A-Z]',pass1):
            messages.error(request,"Password should have atleast one character")
            return render(request,"todo_app/signup.html")
        
        if not re.search(r'[^\W]',pass1):
            messages.error(request,"Atleacst you should have 1 speacial character")
            return render(request,"todo_app/signup.html")
        
        #create user 
        user = User.objects.create_user(username=username,email=email,password=pass1)
        user.first_name = firstName
        user.last_name = lastName
        user.save()

        messages.success(request,"Your account is regsiter successfully")
        return redirect('loginpage')

    return render(request,'todo_app/signup.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            messages.error(request, "Account does not exist")
            return render(request, 'todo_app/login.html')

        if check_password(password, user.password):
            login(request, user)
            return redirect('todopage')
        else:
            messages.error(request, "Sorry! Incorrect password")

    return render(request, "todo_app/login.html")
@login_required(login_url='/login')
def todo(request):
    if request.method == 'POST':
        title=request.POST.get('title')
        print(title)
        obj=models.TODO(title=title,user=request.user)
        obj.save()
        user=request.user        
        res=models.TODO.objects.filter(user=user).order_by('-date')
        return redirect('/todopage',{'res':res})
        
    
    res=models.TODO.objects.filter(user=request.user).order_by('-date')
    return render(request, 'todo_app/todo.html',{'res':res,})
@login_required(login_url='/login')
def edit_todo(request,srno):
    if request.method == "POST":
        title= request.POST.get('title')
        print(title)
        obj = models.TODO.objects.get(srno= srno)
        obj.title = title
        obj.save()
        user= request.user
        
        return redirect('/todopage')
    
    obj = models.TODO.objects.get(srno= srno)
    return render(request, 'todo_app/edit_todo.html',{'obj':obj})
@login_required(login_url='/login')
def delete_todo(request,srno):
    obj = models.TODO.objects.get(srno=srno)
    obj.delete()
    return redirect('/todopage')
@login_required(login_url='/login')
def signout (request):
    logout(request)
    return redirect('/login')
