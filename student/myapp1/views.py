from django.shortcuts import render,HttpResponse,redirect
from .models import reg,emp,student
from .forms import stu_form

from django.contrib import messages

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

        messages.success(request,"Resgistration Successfully")
        return redirect("/viewdata")
    else:
        messages.warning(request,"Regisration Failed")
        return redirect("/dashboard")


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
        
        em=request.POST["email"]
        ps=request.POST["password"]

        data=reg.objects.filter(email=em,password=ps)
        if data:
            request.session['username']=em   #session start
            
            # return render(request,"dashboard.html")
            return redirect("/dashboard")
        else:
            return redirect("/login")



def dashboard(request):
    if request.session.get("username") is not None:
        email=request.session.get("username")
        data=reg.objects.filter(email=email)
        
        return render(request,"dashboard.html",{'data':data})
    else:
        return redirect("/login")
        

def logout(request):
    del request.session['username']   #session End
    return redirect("/login")


def add_cookie(request):
    msg=HttpResponse("Cookes Set")
    msg.set_cookie("shirt","Red")
    return msg

def view_cookie(request):
    s=request.COOKIES["shirt"]
    return HttpResponse("The color of shirt is "+s)

def fileupload(request):
    return render(request,"fileupload.html")

def file_save(request):
    if request.method=="POST":
        em=request.POST["email"]
        ph=request.FILES["photo"]

        e=emp(email=em,photo=ph)
        e.save() 

        return HttpResponse("Uploaded Succcessfully")
    else:
        return HttpResponse("error")


def form(request):
    s=stu_form()
    return render(request,"form.html",{'s':s})




def submit_eq(request):
    if request.method == "POST":
        fn = request.POST["fullname"]
        em = request.POST["email"]
        ps = request.POST["password"]
        cn = request.POST["contact"]
        gn = request.POST["gender"]
        ct = request.POST["city"]
        cr = request.POST["course"]

        r = student(
            fullname=fn,
            email=em,
            password=ps,
            contact=cn,
            gender=gn,
            city=ct,
            course=cr
        )
        r.save()

        return HttpResponse("Registered Successfully")
    else:
        return HttpResponse("Error")



from django.shortcuts import render
from .models import student
from django.db.models import Count

def student_graph(request):

    gender_data = student.objects.values('gender').annotate(total=Count('id'))

    city_data = student.objects.values('city').annotate(total=Count('id'))

    course_data = student.objects.values('course').annotate(total=Count('id'))

    chart_type = request.GET.get('chart_type', 'bar')

    context = {
        'chart_type': chart_type,
        'gender_data': gender_data,
        'city_data': city_data,
        'course_data': course_data
    }

    return render(request, 'student_graph.html', context)

