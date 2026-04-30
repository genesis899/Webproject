from django.shortcuts import render,redirect
from Guest.models import*
from Admin.models import *
import random
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
# Create your views here.

def UserReg(request):
    dis=tbl_district.objects.all()
    if request.method=="POST":
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        contact=request.POST.get('txt_contact')
        address=request.POST.get('txt_address')
        gender=request.POST.get('txt_gender')
        dob=request.POST.get('txt_dob')
        place=tbl_place.objects.get(id=request.POST.get('sel_place'))
        photo=request.FILES.get('txt_photo')
        password=request.POST.get('txt_password')
        repassword=request.POST.get('txt_repassword')
        emailcount=tbl_user.objects.filter(user_email=email).count()
        if emailcount>0:
            return render(request,'Guest/UserReg.html',{'msg':"Email Already Exists"})
        else:
            tbl_user.objects.create(user_name=name,user_email=email,user_contact=contact,user_address=address,
            user_gender=gender,user_dob=dob,place=place,user_photo=photo,user_password=password)
        return render(request,'Guest/UserReg.html',{'msg':"User Registered"})
    else:
        return render(request,'Guest/UserReg.html',{'district':dis})

def SellerReg(request):
    dis=tbl_district.objects.all()
    if request.method=="POST":
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        contact=request.POST.get('txt_contact')
        address=request.POST.get('txt_address')
        photo=request.FILES.get('txt_photo')
        proof=request.FILES.get('txt_proof')
        place=tbl_place.objects.get(id=request.POST.get('sel_place'))
        password=request.POST.get('txt_password')
        emailcount=tbl_seller.objects.filter(seller_email=email).count()
        if emailcount>0:
            return render(request,'Guest/SellerReg.html',{'msg':"Email Already Exists"})
        else:
            tbl_seller.objects.create(seller_name=name,seller_email=email,seller_contact=contact,seller_address=address,
            place_id=place,seller_photo=photo,seller_proof=proof,seller_password=password)
        return render(request,'Guest/SellerReg.html',{'msg':"Seller Registered"})
    else:
        return render(request,'Guest/SellerReg.html',{'district':dis})

def DoctorReg(request):
    dis=tbl_district.objects.all()
    cat=tbl_category.objects.all()
    if request.method=="POST":
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        contact=request.POST.get('txt_contact')
        address=request.POST.get('txt_address')
        photo=request.FILES.get('txt_photo')
        proof=request.FILES.get('txt_proof')
        category=tbl_category.objects.get(id=request.POST.get('sel_category'))
        place=tbl_place.objects.get(id=request.POST.get('sel_place'))
        password=request.POST.get('txt_password')
        emailcount=tbl_doctor.objects.filter(doctor_email=email).count()
        if emailcount>0:
            return render(request,'Guest/DoctorReg.html',{'msg':"Email Already Exists"})
        else:
            tbl_doctor.objects.create(doctor_name=name,doctor_email=email,doctor_contact=contact,doctor_address=address,
            place_id=place,doctor_photo=photo,doctor_proof=proof,doctor_password=password,category_id=category)
        return render(request,'Guest/DoctorReg.html',{'msg':"Doctor Registered"})
    else:
        return render(request,'Guest/DoctorReg.html',{'district':dis,'category':cat})

    

def Login(request):
    if request.method=="POST":
        email=request.POST.get('txt_email')
        password=request.POST.get('txt_password')
        adminCount=tbl_admin.objects.filter(admin_email=email,admin_password=password).count()
        userCount=tbl_user.objects.filter(user_email=email,user_password=password).count()
        sellerCount=tbl_seller.objects.filter(seller_email=email,seller_password=password).count()
        doctorCount=tbl_doctor.objects.filter(doctor_email=email,doctor_password=password).count() 
        if adminCount>0:
            adminData=tbl_admin.objects.get(admin_email=email,admin_password=password)
            request.session['aid']=adminData.id
            return redirect('Admin:Home')
        elif userCount>0:
            userData=tbl_user.objects.get(user_email=email,user_password=password)
            request.session['uid']=userData.id
            return redirect('User:Home')
        elif sellerCount>0:
            sellerData=tbl_seller.objects.get(seller_email=email,seller_password=password)
            request.session['sid']=sellerData.id
            return redirect('Seller:Home')
        elif doctorCount>0:
            doctorData=tbl_doctor.objects.get(doctor_email=email,doctor_password=password)
            request.session['did']=doctorData.id
            return redirect('Doctor:Home')
        else:
            return render(request,'Guest/Login.html')
    else:
        return render(request,'Guest/Login.html')

def forgotpassword(request):
    if request.method == "POST":
        email = request.POST.get("txt_email")
        user = tbl_user.objects.get(user_email=email)
        otp = random.randint(111111,999999)
        request.session["otp"] = otp
        request.session["fid"] = user.id
        send_mail(
            'Forgot password OTP', #subject
            "\rHello \r" + str(otp) +"\n This is the OTP to reset ur password.\n If you didn't ask to reset your password, you can ignore this email. \r\n Thanks. \r\n Your D MARKET team.",#body
            settings.EMAIL_HOST_USER,
            [email],
        )
        return render(request,"Guest/ForgotPassword.html",{"msg":email})
    else:
        return render(request,"Guest/ForgotPassword.html")

def otp(request):
    if request.method == "POST":
        inp_otp = int(request.POST.get("txt_otp"))
        if inp_otp == request.session["otp"]:
            return redirect("Guest:newpass")
        else:
            return render(request,"Guest/OTP.html",{"msg":"OTP Does not Matches..!!"})
    else:
        return render(request,"Guest/OTP.html")

def newpass(request):
    if request.method == "POST":
        user = tbl_user.objects.get(id=request.session["fid"])
        if request.POST.get("txt_new_pass") == request.POST.get("txt_con_pass"):
            user.user_password = request.POST.get("txt_con_pass")
            user.save()
            return render(request,"Guest/NewPassword.html",{"msg1":"Password Updated Sucessfully...."})
        else:
            return render(request,"Guest/NewPassword.html",{"msg":"Error in confirm password..!!!"})
    else:
        return render(request,"Guest/NewPassword.html")

def Ajaxplace(request):
    districtid=tbl_district.objects.get(id=request.GET.get('disid'))
    place=tbl_place.objects.filter(district=districtid)
    return render(request,"Guest/Ajaxplace.html",{'place':place})

def index(request):
    doctors = tbl_doctor.objects.filter(doctor_status=1)
    return render(request,"Guest/index.html",{"doctors": doctors})

def about(request):
    return render(request,"Guest/about.html")

   

