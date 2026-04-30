from django.db import models
from Guest.models import *
from Seller.models import*
# Create your models here.

class tbl_complaint(models.Model):
    complaint_title=models.CharField(max_length=30)
    complaint_content=models.CharField(max_length=30)
    complaint_reply=models.CharField(max_length=30,null=True)
    complaint_status=models.IntegerField(default=0)
    complaint_date=models.DateField(auto_now_add=True)
    user_id=models.ForeignKey(tbl_user, on_delete=models.CASCADE)

class tbl_request(models.Model):
    request_date=models.DateField(auto_now_add=True)
    request_content=models.CharField(max_length=50)
    request_status=models.IntegerField(default=0)
    request_todate=models.DateField()
    request_amount=models.IntegerField(max_length=30,null=True)
    user_id=models.ForeignKey(tbl_user, on_delete=models.CASCADE)
    doctor_id=models.ForeignKey(tbl_doctor,on_delete=models.CASCADE)

class tbl_booking(models.Model):
    booking_date=models.DateField(auto_now_add=True)
    booking_status=models.IntegerField(default=0)
    booking_amount=models.CharField(max_length=60,null=True)
    user=models.ForeignKey(tbl_user, on_delete=models.CASCADE)

class tbl_cart(models.Model):
    cart_qty=models.IntegerField(default=0)
    cart_status=models.IntegerField(default=0)
    product=models.ForeignKey(tbl_product,on_delete=models.CASCADE)
    booking=models.ForeignKey(tbl_booking,on_delete=models.CASCADE)

class tbl_rating(models.Model):
    user_review=models.CharField(max_length=500)
    rating_data=models.IntegerField()
    datetime=models.DateTimeField(auto_now_add=True)
    user_id=models.ForeignKey(tbl_user,on_delete=models.CASCADE)
    product_id=models.ForeignKey(tbl_product,on_delete=models.CASCADE,null=True)
    doctor_id=models.ForeignKey(tbl_doctor,on_delete=models.CASCADE)

















