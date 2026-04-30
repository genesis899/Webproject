from django.shortcuts import render,redirect
from Guest.models import*
from Seller.models import *
from django.http import JsonResponse
# Create your views here.
def Home(request):
    if 'sid' not in request.session:
        return redirect('Guest:Login')
    return render(request,'Seller/Home.html')

def Myprofile(request):
    if 'sid' not in request.session:
        return redirect('Guest:Login')
    sellerData=tbl_seller.objects.get(id=request.session['sid'])
    return render(request,'Seller/Myprofile.html',{'sellerData':sellerData})

def Editprofile(request):
    if 'sid' not in request.session:
        return redirect('Guest:Login')
    sellerData=tbl_seller.objects.get(id=request.session['sid'])
    if request.method == 'POST':
        sellerData.seller_name=request.POST.get('txt_name')
        sellerData.seller_email=request.POST.get('txt_email')
        sellerData.seller_contact=request.POST.get('txt_contact')
        sellerData.seller_address=request.POST.get('txt_area')
        sellerData.save()
        return render(request,'Seller/Editprofile.html',{'msg':'Data Updated..'})
    else:
        return render(request,'Seller/Editprofile.html',{'sellerData':sellerData})

def Changepass(request):
    if 'sid' not in request.session:
        return redirect('Guest:Login')
    sellerData=tbl_seller.objects.get(id=request.session['sid'])
    if request.method =='POST':
        sellerpassword=sellerData.seller_password
        oldpassword=request.POST.get('txt_oldpass')
        newpassword=request.POST.get('txt_newpass')
        retypepassword=request.POST.get('txt_retypepass')
        if oldpassword==sellerpassword:
            if newpassword==retypepassword:
                sellerData.seller_password=retypepassword
                sellerData.save()
                return render(request,'Seller/Changepass.html',{'msg':'Password Updated..'})
            else:
                return render(request,'Seller/Changepass.html',{'msg':'Password Mismatched..'})
        else:
            return render(request,'Seller/Changepass.html',{'msg':'Enter Correct Password ..'})
    else:
        return render(request,'Seller/Changepass.html')

def Addproduct(request):
    if 'sid' not in request.session:
        return redirect('Guest:Login')
    typeData=tbl_type.objects.all()
    brand=tbl_brand.objects.all()
    productData=tbl_product.objects.filter(seller=request.session['sid'])
    if request.method == 'POST':
        product_name=request.POST.get('txt_name')
        product_details=request.POST.get('txt_details')
        product_type=tbl_type.objects.get(id=request.POST.get('sel_type'))
        product_productcategory=tbl_productcategory.objects.get(id=request.POST.get('sel_product'))
        product_brand=tbl_brand.objects.get(id=request.POST.get('sel_brand'))
        product_price=request.POST.get('txt_price')
        product_photo=request.FILES.get('txt_photo')
        tbl_product.objects.create(product_name=product_name,product_details=product_details,product_price=product_price,product_type=product_type,
        brand=product_brand,productcategory=product_productcategory,product_photo=product_photo,seller=tbl_seller.objects.get(id=request.session['sid']))
        return render(request,'Seller/Addproduct.html',{'msg':'Product Updated..'})
    else:
        return render(request,'Seller/Addproduct.html',{'productData':productData,'typeData':typeData,'brand':brand,})

def addstock(request,pid):
    if 'sid' not in request.session:
        return redirect('Guest:Login')
    productid=tbl_product.objects.get(id=pid)
    if request.method=='POST':
        qnty=request.POST.get('txt_stock')
        tbl_stock.objects.create(stock_qnty=qnty,product=productid)
        return render(request,'Seller/Stock.html',{'msg':'Stock Added..'})
    else:
        return render(request,'Seller/Stock.html',{'productid':productid})


def logout(request):
    if 'sid' not in request.session:
        return redirect('Guest:Login')
        del request.session['sid']
        return redirect('Guest:Login')


def AjaxCategory(request):
    type_id = request.GET.get("tid")
    category = tbl_productcategory.objects.filter(type=type_id)

    data = []
    for i in category:
        data.append({
            "id": i.id,
            "name": i.productcategory_name
        })

    return JsonResponse(data, safe=False)

