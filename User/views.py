from django.shortcuts import render,redirect
from Guest.models import*
from User.models import *
from Admin.models import*
from Seller.models import*
from Doctor.models import*
from django.db.models import Sum
from django.http import JsonResponse
# Create your views here.

def Home(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    doctors = tbl_doctor.objects.filter(doctor_status=1)  # Only approved doctors
    return render(request, 'User/Home.html', {"doctors": doctors})

def Myprofile(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    userData=tbl_user.objects.get(id=request.session['uid'])
    return render(request,'User/Myprofile.html',{'userData':userData})

def Editprofile(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    userData=tbl_user.objects.get(id=request.session['uid'])
    if request.method == 'POST':
        userData.user_name=request.POST.get('txt_name')
        userData.user_email=request.POST.get('txt_email')
        userData.user_contact=request.POST.get('txt_contact')
        userData.user_address=request.POST.get('txt_area')
        userData.save()
        return render(request,'User/Editprofile.html',{'msg':'Data Updated..'})
    else:
        return render(request,'User/Editprofile.html',{'userData':userData})

def Changepass(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    userData=tbl_user.objects.get(id=request.session['uid'])
    if request.method =='POST':
        userpassword=userData.user_password
        oldpassword=request.POST.get('txt_oldpass')
        newpassword=request.POST.get('txt_newpass')
        retypepassword=request.POST.get('txt_retypepass')
        if oldpassword==userpassword:
            if newpassword==retypepassword:
                userData.user_password=retypepassword
                userData.save()
                return render(request,'User/Changepass.html',{'msg':'Password Updated..'})
            else:
                return render(request,'User/Changepass.html',{'msg':'Password Mismatched..'})
        else:
            return render(request,'User/Changepass.html',{'msg':'Enter Correct Password ..'})
    else:
        return render(request,'User/Changepass.html')
    
def Complaint(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    userData=tbl_user.objects.get(id=request.session['uid'])
    if request.method =='POST':
        title=request.POST.get('txt_title')
        Complaint=request.POST.get('txt_content')
        tbl_complaint.objects.create(complaint_title=title,complaint_content=Complaint,user_id=userData)
        return render(request,'User/Complaint.html',{'msg':'Complaint Updated'})
    else:
        return render(request,'User/Complaint.html')

def Viewproducts(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    productData=tbl_product.objects.filter(product_status=1)
    typeData=tbl_type.objects.all()
    productcategory=tbl_productcategory.objects.all()
    return render(request,'User/Viewproducts.html',{'productData':productData,'typeData':typeData,'productcategory':productcategory})


def AddCart(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    return render(request,"User/AjaxProduct.html")

def AjaxProduct(request):
    typeId=tbl_type.objects.get(id=request.GET.get('disid'))
    productData=tbl_product.objects.filter(product_type=typeId)
    return render(request,"User/AjaxProduct.html",{'productData':productData})
def AjaxProductByCategory(request):
    catId = tbl_productcategory.objects.get(id=request.GET.get('catid'))
    productData = tbl_product.objects.filter(productcategory=catId)
    return render(request, "User/AjaxProduct.html", {'productData': productData})

def Viewinfo(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    infodata=tbl_info.objects.all()
    return render(request,'User/Viewinfo.html',{'infodata':infodata})

def Viewdoctor(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    category=tbl_category.objects.all()
    DoctorData=tbl_doctor.objects.all()
    ar = [1, 2, 3, 4, 5]
    parry = []
    for i in DoctorData:
        tot = 0
        ratecount = tbl_rating.objects.filter(doctor_id=i.id).count()

        if ratecount > 0:
            ratedata = tbl_rating.objects.filter(doctor_id=i.id)
            for j in ratedata:
                tot += j.rating_data
            avg = tot // ratecount
            parry.append(avg)
        else:
            parry.append(0)

    datas = zip(DoctorData, parry)
    
    return render(request,'User/Viewdoctor.html',{'DoctorData':DoctorData,'DoctorData':datas,'ar':ar,'category':category})

def AjaxDoc(request):
    cat_id = request.GET.get('catid')
    
    if cat_id:
        doctors = tbl_doctor.objects.filter(category_id=cat_id)
    else:
        doctors = tbl_doctor.objects.all()

    # Calculate average ratings
    parry = []
    for doc in doctors:
        ratings = tbl_rating.objects.filter(doctor_id=doc.id)
        if ratings.exists():
            avg = sum(r.rating_data for r in ratings) // ratings.count()
            parry.append(avg)
        else:
            parry.append(0)

    datas = zip(doctors, parry)
    
    return render(request, "User/AjaxDoctor.html", {'DoctorData': datas, 'ar': [1,2,3,4,5]})

def Request(request,id):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    requestDoctor=tbl_doctor.objects.get(id=id)
    userData=tbl_user.objects.get(id=request.session['uid'])
    if request.method == 'POST':
        Date=request.POST.get('txt_date')
        Content=request.POST.get('txt_content')
        tbl_request.objects.create(request_todate=Date,request_content=Content,user_id=userData,doctor_id=requestDoctor)
        return render(request,'User/Request.html',{'msg':'Request Sended'})
    else:
        return render(request,'User/Request.html')

def AddCart(request,pid):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    productdata=tbl_product.objects.get(id=pid)
    userdata=tbl_user.objects.get(id=request.session["uid"])
    bookingcount=tbl_booking.objects.filter(user=userdata,booking_status=0).count()
    if bookingcount>0:
        bookingdata=tbl_booking.objects.get(user=userdata,booking_status=0)
        cartcount=tbl_cart.objects.filter(booking=bookingdata,product=productdata).count()
        if cartcount>0:
            msg="Already added"
            return render(request,"User/Viewproducts.html",{'msg':msg})
        else:
            tbl_cart.objects.create(booking=bookingdata,product=productdata)
            msg="Added To cart"
            return render(request,"User/Viewproducts.html",{'msg':msg})
    else:
        bookingdata = tbl_booking.objects.create(user=userdata)
        tbl_cart.objects.create(booking=tbl_booking.objects.get(id=bookingdata.id),product=productdata)
        msg="Added To cart"
        return render(request,"User/Viewproducts.html",{'msg':msg})

def Mycart(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    if request.method=="POST":
        bookingdata=tbl_booking.objects.get(id=request.session["bookingid"])
        bookingdata.booking_amount=request.POST.get("carttotalamt")
        bookingdata.booking_status=1
        bookingdata.save()
        cart = tbl_cart.objects.filter(booking=bookingdata)
        for i in cart:
            i.cart_status = 1
            i.save()
        return redirect("User:payment")
    else:
        bookcount = tbl_booking.objects.filter(user=request.session["uid"],booking_status=0).count()
        if bookcount > 0:
            book = tbl_booking.objects.get(user=request.session["uid"],booking_status=0)
            request.session["bookingid"] = book.id
            cart = tbl_cart.objects.filter(booking=book)
            for i in cart:
                total_stock = tbl_stock.objects.filter(product=i.product.id).aggregate(total=Sum('stock_qnty'))['total']
                total_cart = tbl_cart.objects.filter(product=i.product.id, cart_status=1).aggregate(total=Sum('cart_qty'))['total']
                # print(total_stock)
                # print(total_cart)
                if total_stock is None:
                    total_stock = 0
                if total_cart is None:
                    total_cart = 0
                total =  total_stock - total_cart
                i.total_stock = total
            return render(request,"User/Mycart.html",{'cartdata':cart})
        else:
            return render(request,"User/Mycart.html")
   
def DelCart(request, did):
    if 'uid' not in request.session:
        return redirect('Guest:Login')

    tbl_cart.objects.get(id=did).delete()
    return redirect("User:Mycart")

def CartQty(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')

    qty = int(request.GET.get('QTY', 1))
    cartid = request.GET.get('ALT')

    cartdata = tbl_cart.objects.get(id=cartid)

    # TOTAL STOCK
    total_stock = tbl_stock.objects.filter(
        product=cartdata.product.id
    ).aggregate(total=Sum('stock_qnty'))['total'] or 0

    # TOTAL ALREADY ORDERED (optional safety)
    total_cart = tbl_cart.objects.filter(
        product=cartdata.product.id,
        cart_status=1
    ).aggregate(total=Sum('cart_qty'))['total'] or 0

    available_stock = total_stock - total_cart

    # VALIDATION
    if qty > available_stock:
        qty = available_stock
    if qty < 1:
        qty = 1

    cartdata.cart_qty = qty
    cartdata.save()

    return JsonResponse({'status': 'ok', 'qty': qty})

def Booking(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    bookings = tbl_booking.objects.select_related('user').prefetch_related('tbl_cart_set__product').all()
    context = {
        'bookings': bookings
    }
    return render(request,'Booking.html', context)

def payment(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    bookingData=tbl_booking.objects.get(id=request.session["bookingid"])
    amount=bookingData.booking_amount
    if request.method == 'POST':
        bookingData.booking_status=2
        bookingData.save()
        return redirect("User:loader")
    return render(request,"User/Payment.html",{'amount':amount})



def loader(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    return render(request,"User/Loader.html")

def paymentsuc(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    return render(request,"User/Payment_suc.html")



def MyRequest(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    userData=tbl_user.objects.get(id=request.session['uid'])
    requestdata=tbl_request.objects.filter(user_id=userData)
    return render(request,"User/MyRequest.html",{'requestdata':requestdata})
    
def reqPayment(request,did):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    bookingData=tbl_request.objects.get(id=did)
    amount=bookingData.request_amount
    if request.method == 'POST':
        bookingData.request_status=4
        bookingData.save()
        return redirect("User:loader")
    return render(request,"User/Payment.html",{'amount':amount})


def logout(request):
    if 'uid' not in request.session:
        return redirect('Guest:Login')
    del request.session['uid']
    return redirect('Guest:index')

def rating(request,mid):
    parray=[1,2,3,4,5]
    mid=mid
    # wdata=tbl_booking.objects.get(id=mid)
    
    counts=0
    counts=stardata=tbl_rating.objects.filter(doctor_id=mid).count()
    if counts>0:
        res=0
        stardata=tbl_rating.objects.filter(doctor_id=mid).order_by('-datetime')
        for i in stardata:
            res=res+i.rating_data
        avg=res//counts
        # print(avg)
        return render(request,"User/Rating.html",{'mid':mid,'data':stardata,'ar':parray,'avg':avg,'count':counts})
    else:
         return render(request,"User/Rating.html",{'mid':mid})

def ajaxstar(request):
    parray=[1,2,3,4,5]
    rating_data=request.GET.get('rating_data')
    
    user_review=request.GET.get('user_review')
    pid=request.GET.get('pid')
    # wdata=tbl_booking.objects.get(id=pid)
    tbl_rating.objects.create(user_id=tbl_user.objects.get(id=request.session['uid']),user_review=user_review,rating_data=rating_data,doctor_id=tbl_doctor.objects.get(id=pid))
    stardata=tbl_rating.objects.filter(doctor_id=pid).order_by('-datetime')
    return render(request,"User/AjaxRating.html",{'data':stardata,'ar':parray})

def starrating(request):
    r_len = 0
    five = four = three = two = one = 0
    # cdata = tbl_booking.objects.get(id=request.GET.get("pdt"))
    rate = tbl_rating.objects.filter(doctor_id=request.GET.get("pdt"))
    ratecount = tbl_rating.objects.filter(doctor_id=request.GET.get("pdt")).count()
    for i in rate:
        if int(i.rating_data) == 5:
            five = five + 1
        elif int(i.rating_data) == 4:
            four = four + 1
        elif int(i.rating_data) == 3:
            three = three + 1
        elif int(i.rating_data) == 2:
            two = two + 1
        elif int(i.rating_data) == 1:
            one = one + 1
        else:
            five = four = three = two = one = 0
        # print(i.rating_data)
        # r_len = r_len + int(i.rating_data)
    # rlen = r_len // 5
    # print(rlen)
    result = {"five":five,"four":four,"three":three,"two":two,"one":one,"total_review":ratecount}
    return JsonResponse(result)

def AjaxProductcategory(request):
    productcategory=tbl_productcategory.objects.filter(type=request.GET.get("categoryId"))
    return render(request,"User/AjaxProductcategory.html",{'productcategory':productcategory})

