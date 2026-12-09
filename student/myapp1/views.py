from django.shortcuts import render,HttpResponse,redirect
from .models import reg

# Create your views here.
def home(request):
    return render(request,"home.html")

def about(request):
    return render(request,"about.html")

def register(request):
    return render(request,"reg.html")

def formsave(request):
    if request.method=="POST":
        fn=request.POST["fullname"]
        em=request.POST["email"]
        ps=request.POST["password"]
        cn=request.POST["contact"]
        ct=request.POST["city"]

        r=reg(fullname=fn,email=em,password=ps,contact=cn,city=ct)
        r.save()

        return HttpResponse("Registrer Succcessfully")
    else:
        return HttpResponse("Error")


def viewdata(request):
        data=reg.objects.all().order_by('-id')
        return render(request,'viewdata.html',{'data':data})

# def delete(request,id):
#     reg.objects.filter(id=id).delete()
#     return redirect("/viewdata")

def delete(request):
    id=request.GET["id"]
    reg.objects.filter(id=id).delete()

    return redirect("/viewdata")


def update(request):
    id=request.GET["id"]
    data=reg.objects.filter(id=id)
    return render(request,"update.html",{'data':data})

def form_update(request):
    if request.method=="POST":
        id=request.POST["id"]
        fn=request.POST["fullname"]
        em=request.POST["email"]
        ps=request.POST["password"]
        cn=request.POST["contact"]
        ct=request.POST["city"]

        reg.objects.filter(id=id).update(fullname=fn,email=em,password=ps,contact=cn,city=ct)
        return redirect("/viewdata")
    else:
        return "Error"     


def login(request):
    return render(request,"login.html")
      
def login_save(request):
    if request.method=="POST":
        nm=request.POST["name"]
        ps=request.POST["password"]

        data=reg.objects.filter(fullname=nm,password=ps)
        if data:
            return render(request,"dashboard.html")
        else:
            return redirect("/login")

def logout(request):
    return redirect("/login")


