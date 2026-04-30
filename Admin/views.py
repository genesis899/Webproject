from django.shortcuts import render,redirect
from Admin.models import*
from User.models import*
from Guest.models import*
from Seller.models import*
# Create your views here.
def AdminReg(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    if request.method=="POST":
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        contact=request.POST.get('txt_contact')
        password=request.POST.get('txt_password')
        tbl_admin.objects.create(admin_name=name,admin_email=email,admin_contact=contact,admin_password=password)
        return render(request,'Admin/AdminReg.html',{'msg':"Admin Registered"})
    else:
        return render(request,'Admin/AdminReg.html')

def Home(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    booking = tbl_booking.objects.all().order_by('-booking_date')

    usercount = tbl_user.objects.count()
    sellercount = tbl_seller.objects.count()
    doctorcount = tbl_doctor.objects.count()

    context = {
        "booking": booking,
        "user": usercount,
        "seller": sellercount,
        "doctor": doctorcount,
    }

    return render(request, 'Admin/Home.html', context)

def Viewprofile(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    admin=tbl_admin.objects.get(id=request.session['aid'])
    return render(request, 'Admin/Viewprofile.html',{'admin':admin})


def District(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    dis=tbl_district.objects.all()
    if request.method=="POST":
        district=request.POST.get('txt_district')
        tbl_district.objects.create(district_name=district)
        return render(request,'Admin/District.html',{'msg':"District Added"})
    else:
        return render(request,'Admin/District.html',{'district':dis})

def editdistrict(request,eid):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    editdata = tbl_district.objects.get(id=eid)
    if request.method == "POST":
        district = request.POST.get("txt_district")
        editdata.district_name = district
        editdata.save()
        return render(request,'Admin/District.html',{'msg':'Data Updated..'})
    else:
        return render(request,"Admin/District.html",{'editdata':editdata})

def deldistrict(request,did):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    tbl_district.objects.get(id=did).delete()
    return render(request,'Admin/district.html',{'msg':'data deleted'})

def Place(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    Place=tbl_place.objects.all()
    districtData=tbl_district.objects.all()
    if request.method=="POST":
     Place=request.POST.get('txt_Place')
     district=tbl_district.objects.get(id=request.POST.get('sel_district'))
     tbl_place.objects.create(place_name=Place,district=district)
     return render(request,'Admin/Place.html',{'msg':"Place Added"})
    else:
     return render(request,'Admin/Place.html',{'districtData':districtData,'place':Place})

def editplace(request,eid):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    editdata =tbl_place.objects.get(id=eid)
    districtData=tbl_district.objects.all()
    if request.method =="POST":
        place = request.POST.get("txt_Place")
        district=tbl_district.objects.get(id=request.POST.get('sel_district'))
        editdata.place_name = place
        editdata.district = district
        editdata.save()
        return render(request,'Admin/Place.html',{'msg':'Data Updated..'})
    else:
         return render(request,'Admin/Place.html',{'editdata':editdata,'districtData':districtData})

def delplace(request,did):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    tbl_place.objects.get(id=did).delete()
    return render(request,'Admin/place.html',{'msg':'data deleted'})

def Category(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    cat=tbl_category.objects.all()
    if request.method=="POST":
        Category=request.POST.get('txt_category')
        tbl_category.objects.create(category_name=Category )
        return render(request,'Admin/Category.html',{'msg':"Category Added"})
    else:
        return render(request,'Admin/Category.html',{'category':cat})

def editcategory(request,eid):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    editdata = tbl_category.objects.get(id=eid)
    if request.method == "POST":
        category = request.POST.get("txt_category")
        editdata.category_name = category
        editdata.save()
        return render(request,'Admin/Category.html',{'msg':'Data Updated..'})
    else:
        return render(request,"Admin/Category.html",{'editdata':editdata})

def delcategory(request,did):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    tbl_category.objects.get(id=did).delete()
    return render(request,'Admin/Category.html',{'msg':'data deleted'})

def Productcategory(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')

    productcat = tbl_productcategory.objects.all()
    types = tbl_type.objects.all()

    if request.method == "POST":
        Productcategory = request.POST.get('txt_productcategory')
        type_id = request.POST.get('txt_type')

        type_obj = tbl_type.objects.get(id=type_id)

        tbl_productcategory.objects.create(
            productcategory_name=Productcategory,
            type=type_obj
        )

        return render(request, 'Admin/Productcategory.html', {
            'msg': "Product Added",
            'Productcategory': productcat,
            'types': types
        })

    else:
        return render(request, 'Admin/Productcategory.html', {
            'Productcategory': productcat,
            'types': types
        })

def editproductcategory(request,eid):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    editdata = tbl_productcategory.objects.get(id=eid)
    if request.method == "POST":
        Productcategory = request.POST.get("txt_productcategory")
        editdata.productcategory_name = Productcategory
        editdata.save()
        return render(request,'Admin/Productcategory.html',{'msg':'Data Updated..'})
    else:
        return render(request,"Admin/Productcategory.html",{'editdata':editdata})    

def delproductcategory(request,did):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    tbl_productcategory.objects.get(id=did).delete()
    return render(request,'Admin/Productcategory.html',{'msg':'data deleted'})   

def Subcategory(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    subcat=tbl_Subcategory.objects.all()
    CategoryData=tbl_category.objects.all()
    if request.method=="POST":
        Subcategory=request.POST.get('txt_Subcategory')
        Category=tbl_category.objects.get(id=request.POST.get('sel_category'))
        tbl_Subcategory.objects.create(Subcategory_name=Subcategory,Category=Category)
        return render(request,'Admin/Subcategory.html',{'msg':"Subcategory Added"})
    else:
        return render(request,'Admin/Subcategory.html',{'CategoryData':CategoryData,'Subcategory':subcat}) 

def Brand(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    brand=tbl_brand.objects.all()
    if request.method=="POST":
        brand=request.POST.get('txt_name')
        tbl_brand.objects.create(brand_name=brand)
        return render(request,'Admin/Brand.html',{'msg':"Brand Added"})
    else:
        return render(request,'Admin/Brand.html',{'Brand':brand})

def editbrand(request,eid):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    editdata = tbl_brand.objects.get(id=eid)
    if request.method == "POST":
        Brand = request.POST.get('txt_name')
        editdata.brand_name = Brand
        editdata.save()
        return render(request,'Admin/Brand.html',{'msg':'Data Updated..'})
    else:
        return render(request,"Admin/Brand.html",{'editdata':editdata})

def delbrand(request,did):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    tbl_brand.objects.get(id=did).delete()
    return render(request,'Admin/Brand.html',{'msg':'data deleted'})

def Type(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    typeData=tbl_type.objects.all()
    if request.method=="POST":
        typename=request.POST.get('txt_type')
        tbl_type.objects.create(type_name=typename)
        return render(request,'Admin/Type.html',{'msg':"Type Added"})
    else:
        return render(request,'Admin/Type.html',{'Type':typeData})

def edittype(request,eid):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    editdata = tbl_type.objects.get(id=eid)
    if request.method == "POST":
        Type = request.POST.get('txt_type')
        editdata.type_name = Type
        editdata.save()
        return render(request,'Admin/Type.html',{'msg':'Data Updated..'})
    else:
        return render(request,"Admin/Type.html",{'editdata':editdata})

def deltype(request,did):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    tbl_type.objects.get(id=did).delete()
    return render(request,'Admin/Type.html',{'msg':'data deleted'})

def User(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    UserData=tbl_user.objects.all()
    return render(request,'Admin/Userverification.html',{'UserData':UserData})

def acceptuser(request,acp):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    acceptData = tbl_user.objects.get(id=acp)
    acceptData.user_status=1
    acceptData.save()
    return render(request,'Admin/Userverification.html',{'msg':'Data Accepted..'})

def rejectuser(request,rej):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    rejectData = tbl_user.objects.get(id=rej)
    rejectData.user_status=2
    rejectData.save()
    return render(request,'Admin/Userverification.html',{'msg':'Data reject'})


def Seller(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    SellerData=tbl_seller.objects.all()
    return render(request,'Admin/Sellerverification.html',{'SellerData':SellerData})

def acceptseller(request,acp):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    acceptData = tbl_seller.objects.get(id=acp)
    acceptData.seller_status=1
    acceptData.save()
    return render(request,'Admin/Sellerverification.html',{'msg':'Data Accepted..'})

def rejectseller(request,rej):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    rejectData = tbl_seller.objects.get(id=rej)
    rejectData.seller_status=2
    rejectData.save()
    return render(request,'Admin/Sellerverification.html',{'msg':'Data reject'})

def Doctor(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    DoctorData=tbl_doctor.objects.all()
    return render(request,'Admin/Doctorverification.html',{'DoctorData':DoctorData})

def acceptdoctor(request,acp):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    acceptData = tbl_doctor.objects.get(id=acp)
    acceptData.doctor_status=1
    acceptData.save()
    return render(request,'Admin/Doctorverification.html',{'msg':'Data Accepted..'})

def rejectdoctor(request,rej):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    rejectData = tbl_doctor.objects.get(id=rej)
    rejectData.doctor_status=2
    rejectData.save()
    return render(request,'Admin/Doctorverification.html',{'msg':'Data reject'})

def Viewproducts(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    productData = tbl_product.objects.all()
    return render(request,'Admin/Viewproducts.html',{'productData':productData})

def acceptviewproduct(request,acp):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    acceptproducts = tbl_product.objects.get(id=acp)
    acceptproducts.product_status=1
    acceptproducts.save()
    return render(request,'Admin/Viewproducts.html',{'msg':'Product Accepted ..'})

def rejectviewproducts(request,rej):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    rejectproduct = tbl_product.objects.get(id=rej)
    rejectproduct.product_status=2
    rejectproduct.save()
    return render(request,'Admin/Viewproducts.html',{'msg':'Product reject'})

def Logout(request):
    if 'aid' not in request.session:
        return redirect('Guest:Login')
    del request.session['aid']
    return redirect('Guest:Login')


    




