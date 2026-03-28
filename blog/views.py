from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login,logout
from django.contrib.auth import authenticate
from .forms import *
from .models import *
# Create your views here.
def index(request):
    if request.method=='POST':
        form=ContactForm(request.POST)
        if form.is_valid():
            name=form.cleaned_data['name']
            email=form.cleaned_data['email']
            subject=form.cleaned_data['subject']
            massage = form.cleaned_data['massage']
            form.save()
            return redirect('index')
    else:
        form=ContactForm()
    services =Service.objects.all()
    context = {
        'services': services
    }
    return render(request, 'index.html', {'form': form})
def about(request):
    return render(request,'about.html')
def contact(request):
    return render(request,'contact.html')
def feature(request):
    return render(request,'feature.html')
def price(request):
    return render(request,'price.html')
def quote(request):
    return render(request,'quote.html')
def service(request):
    return render(request,'service.html')
def team(request):
    return render(request,'team.html')
def testimonial(request):
    return render(request,'testimonial.html')
def raqam(request):
    return render(request,'404.html')
def detail(request):
    return render(request,'detail.html')

def login_view(request):
    if request.method=='POST':
        form=AuthenticationForm(data=request.POST)
        if form.is_valid():
            user=form.get_user()
            login(request,user)
            return redirect('index')
    else:
       form=AuthenticationForm()
    return render(request,'login_view.html', {"form":form})

def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')
    return render(request,'logout_view.html')



def forgot_password(request):
    if request.method == "POST":
        form = ForgotPasswordForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            try:
                User.objects.get(username=username)
                request.session["reset_user"] = username
                return redirect("new_password")
            except User.DoesNotExist:
                return render(request, "forgot_password.html", {
                    "form": form,
                    "error": "User not found"
                })
    else:
        form = ForgotPasswordForm()
    return render(request, "forgot_password.html", {"form": form})
def new_password(request):
    if request.method == "POST":
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")
        if new_password == confirm_password:
            username = request.session.get("reset_user")
            user = User.objects.get(username=username)
            user.set_password(new_password)
            user.save()
            return redirect("login")
        else:
            return render(request, "new_password.html", {
                "error": "Passwords do not match"
            })
    return render(request, "new_password.html")

def change_password(request):
    message = ""
    if request.method == "POST":
        form = ChangePasswordForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data["username"]
            old_p = form.cleaned_data["old_password"]
            new_p = form.cleaned_data["new_password"]
            conf_p = form.cleaned_data["confirm_password"]

            user = authenticate(username=username, password=old_p)

            if user is None:
                message = "Error: Old password or username is incorrect."
            elif new_p != conf_p:
                message = "Error: New passwords do not match."
            else:
                user.set_password(new_p)
                user.save()
                message = "Success: Password changed successfully!"
    else:
        form = ChangePasswordForm()

    return render(request, "change_password.html", {"form": form, "message": message})

