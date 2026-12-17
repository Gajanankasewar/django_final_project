from django.shortcuts import render,HttpResponse,redirect
from .models import reg,emp,student
from .forms import stu_form

from django.contrib import messages


import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

import markdown

load_dotenv()
print(os.getenv("GEMINI_API_KEY") is not None)

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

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
        messages.success(request,"Updation completed Successfully")
        return redirect("/viewdata")
    else:
        messages.warning(request,"Error")
        return redirect("/viewdata")    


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
            
            messages.success(request,"Login Successfully")
            return redirect("/dashboard")
        else:
            messages.warning(request,"Login Failed")
            return redirect("/login")

    else:
        return HttpResponse("Error")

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
    if request.method == "POST":
        em = request.POST["email"]
        ph = request.FILES["photo"]

        e = emp(email=em, photo=ph, description="Generating description...")
        e.save()

        try:
            ph.seek(0)
            image_bytes = ph.read()
            image_type = ph.content_type

            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=[
                    "Describe this image briefly. Identify important objects, colors and details.",
                    types.Part.from_bytes(
                        data=image_bytes,
                        mime_type=image_type
                    )
                ]
            )

            e.description = response.text
            e.save()

        except Exception as error:
            e.description = "Description could not be generated. Please try again."
            e.save()
            print(error)

        return redirect("/view_image")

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


def view_image(request):
    data = emp.objects.last()

    if data:
        data.description = markdown.markdown(data.description)

    return render(request, "fileupload.html", {'data': data})
