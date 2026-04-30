from django.db import models
from Admin.models import *
# Create your models here.
class tbl_user(models.Model):
    user_name = models.CharField(max_length=50)
    user_email = models.CharField(max_length=50)
    user_contact = models.CharField(max_length=50)
    user_address = models.CharField(max_length=50)
    user_gender = models.CharField(max_length=50)
    user_password = models.CharField(max_length=50)
    user_dob = models.DateField()
    user_status = models.IntegerField(default=0)
    user_photo = models.FileField(upload_to="Assets/User/")
    place = models.ForeignKey(tbl_place,on_delete=models.CASCADE)

class tbl_seller(models.Model):
    seller_name =  models.CharField(max_length=50)
    seller_email = models.CharField(max_length=50)
    seller_contact = models.CharField(max_length=50)
    seller_address = models.CharField(max_length=50)
    seller_photo = models.FileField(upload_to="Assets/Seller/")
    seller_proof = models.FileField(upload_to="Assets/Seller/")
    seller_password = models.CharField(max_length=50)
    place_id = models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    seller_status = models.IntegerField(default=0)

class tbl_doctor(models.Model):
    doctor_name = models.CharField(max_length=50)
    doctor_email = models.CharField(max_length=50)
    doctor_contact = models.CharField(max_length=50)
    doctor_address = models.CharField(max_length=50)
    doctor_photo = models.FileField(upload_to="Assets/Doctor/")
    doctor_proof = models.FileField(upload_to="Assets/Doctor/")
    doctor_password = models.CharField(max_length=50)
    doctor_status = models.IntegerField(default=0)
    place_id = models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    category_id = models.ForeignKey(tbl_category,on_delete=models.CASCADE)





 


    
