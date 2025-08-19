from django.shortcuts import render,redirect
from .models import *
from django.contrib import messages
from django.contrib.auth import login as auth_login,authenticate,logout as auth_logout


# Create your views here.
def index(request):
    return render(request, 'index.html')

def table(request):
    allcellular = CustomUser.objects.all()
    return render(request,'table.html',{"alldata":allcellular})

def Drappoinment(request):
    alldrregistration = DRregistration.objects.all()
    return render(request,'Drappoinment.html',{"alldetails":alldrregistration})

def productdetails(request):
    allproductdetails = Product.objects.all()
    return render(request,'productdetails.html',{"alldetails":allproductdetails})
    

def Vlogpage(request):
    allVlogpage = Vlog.objects.all() 
    return render(request,'Vlogpage.html',{"alldetails":allVlogpage})

def Myvlogs(request):
    allMyvlogs =Vlog.objects.filter(linktouser=request.user)
    return render(request,'Myvlogs.html',{"alldetails":allMyvlogs})
    
def login(request):
    if request.POST:
        username = request.POST['inpusername']
        password = request.POST['inppassword']
        u = authenticate(username=username,password=password)
        if u is not None:
            auth_login(request,u)
            return redirect('/loginpg')

        else:
            if CustomUser.objects.filter(username=username).exists():
                if CustomUser.objects.get(username=username).is_active ==0:
                    message.error(request,'user not approved or blocked')
                else:
                    messages.error(request,'Invalid password')
            else:
                messages.error(request,'Invalid username or password')

    return render(request,'login.html')

def logout(request):
    auth_logout(request)
    messages.success(request,'you have been logged out successfully')
    return redirect('/login')


def cellularRegistration(request):
    if request.POST:
        nme = request.POST['inpname']
        adres = request.POST['inpadress']
        plce = request.POST['inpplce']
        emil = request.POST['inpeml']
        age = request.POST['inpage']
        pswd = request.POST['pswd']
        nmbr = request.POST['numbr']
        image = request.FILES['img']
        if CustomUser.objects.filter(username = emil).exists():
            messages.info(request,'user taken')
        else:
            x = CustomUser.objects.create_user(password=pswd,username = emil,age=age,adress=adres,place=plce,number=nmbr,first_name=nme,image=image)
            x.save()
            messages.info(request,'success')
    return render(request,'cellularRegistration.html')

def phone(request):
    return render(request,'phone.html')

def drregistration(request):
    if request.POST:
        nme = request.POST['name1']
        lstnme = request.POST['name2'] 
        dob = request.POST['dob']
        age = request.POST['Age'] 
        gendr = request.POST['gndr']
        adrs = request.POST['Adrs']
        no = request.POST['numbr']
        plce = request.POST['plce']  
        department = request.POST['dept']
        detail = request.POST['detail']
        if DRregistration.objects.filter(number=no).exists():
            messages.info(request,"user taken")
        else:
            y = DRregistration.objects.create(name=nme+lstnme,dateofbirth=dob,age=age,gender=gendr,adress=adrs,number=no,place=plce,department=department,procedure=detail)   
            y.save()      
        messages.info(request,'success')
    return render(request,'DRregistration.html')

def product(request):
    if request.POST:
        name = request.POST['inpname']
        price = request.POST['inpnumber']
        size = request.POST['size']
        color = request.POST['clr']
        ram = request.POST['ram']
        modelnumber = request.POST['num']
        simtype = request.POST['sim']
        rating= request.POST['numb']
        image = request.FILES['img']

        if Product.objects.filter(modelnumber=modelnumber).exists():
            messages.info(request,"user taken")
        else:
            p = Product.objects.create(name=name,price=price,size=size,color=color,ram=ram,modelnumber=modelnumber,simtype=simtype,rating=rating,image=image)
            p.save()
            messages.info(request,'success')
    return render(request,'product.html')

def loginpg(request):
    return render(request,'loginpg.html')

def profile(request):
    return render(request,'profile.html')
    



def addVlog(request):
    if request.POST:
        image = request.FILES['img']
        location = request.POST['loctn']
        content = request.POST['cntnt']
        tovlog = Vlog.objects.create(image = image, location = location, content = content, linktouser = request.user)
    return render(request,'vlog.html') 

def Vlogpage(request):
    allVlogpage = Vlog.objects.all()
    return render(request,'Vlogpage.html',{"alldetails":allVlogpage})

def Myvlogs(request):
    allMyvlogs =Vlog.objects.filter(linktouser=request.user)
    return render(request,'Myvlogs.html',{"alldetails":allMyvlogs})
         
def deletemypost(request):
    a = request.GET['zid']
    data = Vlog.objects.get(id = a)
    data.delete()
    return redirect('/Myvlogs')

def comment(request):
    vid = request.GET['Cid']
    thevlog = Vlog.objects.get(id = vid)
    vlogcomments = Comment.objects.filter(linktovlog = thevlog)
    if request.POST:
        comment = request.POST['cmnt']
        tocomment = Comment.objects.create(linktouser = request.user,comment=comment,linktovlog=thevlog) 
        tocomment.save()
        messages.info(request,"comment added successfully")
    return render(request,'comment.html',{"comments":vlogcomments,'vlog':thevlog})

def commentpage(request):
    allcommentpage= Comment.objects.filter()
    return render(request,'commentpage.html',{"alldetails":allcommentpage})



def blog1(request):
    if request.POST:
        location= request.POST['lctn']
        content=request.POST['cntnt']
        if blog.objects.filter(content=content).exists():
            messages.info(request,"content is doesnt exist")
        else:
            toblog=blog.objects.create(location=location,content=content,linktouser=request.user)
            toblog.save()
            messages.info(request,'success')
    return render(request,'blog.html')
def blogtable(request):
    allblogtable = blog.objects.all()          
    p0
    return render(request,'blogtable.html',{"allblogdetails":allblogtable})          

def myblogs(request):
    allmyblogs =blog.objects.filter(linktouser=request.user)
    return render(request,'myblogs.html',{"alldetails":allmyblogs})
    
def deleteblogs(request):
    b = request.GET['aid']
    data = blog.objects.get(id = b)
    data.delete()
    return redirect('/myblogs')
def blogcomments(request):
    bid =request.GET['Bcid']
    theblog =blog.objects.get(id = bid)
    blogcomments = Blogcomments.objects.filter(linktoblog=theblog)
    if request.POST:
        blogcomments = request.POST['blgcmnt']
        toblogcomments = Blogcomments.objects.create(comment = blogcomments,linktoblog=theblog,linktouser=request.user)
        toblogcomments.save()
        messages.info(request,'blogcomments added successfully')
        return redirect(f"/blogcomments/?Bcid={bid}")
    return render(request,'blogcomments.html',{"blogcomments":blogcomments,'blog':theblog})

    