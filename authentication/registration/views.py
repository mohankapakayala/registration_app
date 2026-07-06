from django.shortcuts import render
from .forms import RegistrationForm
from django.contrib.auth import logout 
# Create your views here.
def register(req):

    if req.method=='POST':
        form=RegistrationForm(req.POST)
        if form.is_valid():
            form.save()
        else:
            print("FORM ERRORS:", form.errors.as_data())
    else:
        form =RegistrationForm()

    return render(req,'registration/form.html',{"form":form})


def user_logout(req):
    logout(req)
    return render(req,'registration/logout.html')

def user_profile(req):
    return render(req,'registration/profile.html')