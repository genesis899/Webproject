from django.shortcuts import render,redirect
from Guest.models import*
from Doctor.models import *
from User.models import*
# Create your views here.
def Home(request):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    return render(request,'Doctor/Home.html')

def Myprofile(request):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    doctorData=tbl_doctor.objects.get(id=request.session['did'])
    return render(request,'Doctor/Myprofile.html',{'doctorData':doctorData})

def Editprofile(request):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    doctorData=tbl_doctor.objects.get(id=request.session['did'])
    if request.method == 'POST':
        doctorData.doctor_name=request.POST.get('txt_name')
        doctorData.doctor_email=request.POST.get('txt_email')
        doctorData.doctor_contact=request.POST.get('txt_contact')
        doctorData.doctor_address=request.POST.get('txt_area')
        doctorData.save()
        return render(request,'Doctor/Editprofile.html',{'msg':'Data Updated..'})
    else:
        return render(request,'Doctor/Editprofile.html',{'doctorData':doctorData})

def Changepass(request):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    doctorData=tbl_doctor.objects.get(id=request.session['did'])
    if request.method =='POST':
        doctorpassword=doctorData.doctor_password
        oldpassword=request.POST.get('txt_oldpass')
        newpassword=request.POST.get('txt_newpass')
        retypepassword=request.POST.get('txt_retypepass')
        if oldpassword==doctorpassword:
            if newpassword==retypepassword:
                doctorData.doctor_password=retypepassword
                doctorData.save()
                return render(request,'Doctor/Changepass.html',{'msg':'Password Updated..'})
            else:
                return render(request,'Doctor/Changepass.html',{'msg':'Password Mismatched..'})
        else:
            return render(request,'Doctor/Changepass.html',{'msg':'Enter Correct Password ..'})
    else:
        return render(request,'Doctor/Changepass.html')


def Addinfo(request):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    doctorData=tbl_doctor.objects.get(id=request.session['did'])
    infodata=tbl_info.objects.all()
    if request.method=="POST":
        content=request.POST.get('txt_content')
        file=request.FILES.get('txt_file')
        tbl_info.objects.create(info_content=content,info_file=file,doctor_id=doctorData)
        return render(request,'Doctor/Addinfo.html',{'msg':"Information Added"})
    else:
        return render(request,'Doctor/Addinfo.html',{'infodata':infodata})

def delinfo(request,did):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    tbl_info.objects.get(id=did).delete()
    return render(request,'Doctor/Addinfo.html',{'msg':'data deleted'})

def Viewrequest(request):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    doctorData=tbl_doctor.objects.get(id=request.session['did'])
    RequestData=tbl_request.objects.filter(doctor_id=doctorData)
    return render(request,'Doctor/Viewrequest.html',{'RequestData':RequestData})


def acceptrequest(request,acp):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    acceptRequest = tbl_request.objects.get(id=acp)
    acceptRequest.request_status=1
    acceptRequest.save()
    return render(request,'Doctor/Viewrequest.html',{'msg':'Request Accepted..'})

def rejectrequest(request,rej):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    rejectrequest = tbl_request.objects.get(id=rej)
    rejectrequest.request_status=2
    rejectrequest.save()
    return render(request,'Doctor/Viewrequest.html',{'msg':'Request Reject'})

def AddAmount(request,amt):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    booking=tbl_request.objects.get(id=amt)
    if request.method =="POST":
       Amount=request.POST.get('txt_amount')
       booking.request_status=3
       booking.request_amount=Amount
       booking.save()
       return render(request,'Doctor/AddAmount.html',{'msg':'Amount Added','amt':amt})
    else:
       return render(request,'Doctor/AddAmount.html')


def logout(request):
    if 'did' not in request.session:
        return redirect('Guest:Login')
    del request.session['did']
    return redirect('Guest:index')







