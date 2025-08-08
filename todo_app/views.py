from django.shortcuts import render,redirect

from django.contrib import messages


# Create your views here.
def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        firstName = request.POST.get('firstName')
        lastName = request.POST.get('lastName')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        pass1 = request.POST.get('pass1')
        pass2 = request.POST.get('pass2')
        terms = request.POST.get('terms')

        # print(f"DEBUG: username={username}, firstName={firstName},lastName= {lastName}, email={email}, phone={phone}, terms={terms}")
        # print(f"DEBUG: pass1={pass1}, pass2={pass2}")

        if not all ([username,firstName,lastName,email,pass1,phone,pass2]):
            messages.error(request,"Donot leave empty")
            return render(request, 'todo_app/signup.html')
    context = {}
    return render(request,'todo_app/signup.html', context)
