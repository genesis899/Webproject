from django.db import models

# Create your models here.  
class tbl_district(models.Model):
    district_name=models.CharField(max_length=30)

class tbl_category(models.Model):
    category_name=models.CharField(max_length=30)



class tbl_admin(models.Model):
    admin_name=models.CharField(max_length=30)
    admin_email=models.CharField(max_length=30)
    admin_contact=models.CharField(max_length=30)
    admin_password=models.CharField(max_length=30)

class tbl_place(models.Model):
    place_name=models.CharField(max_length=50)
    district=models.ForeignKey('tbl_district',on_delete=models.CASCADE)

class tbl_Subcategory(models.Model):
    Subcategory_name=models.CharField(max_length=50)
    Category=models.ForeignKey('tbl_category',on_delete=models.CASCADE)

class tbl_brand(models.Model):
    brand_name=models.CharField(max_length=50)

class tbl_type(models.Model):
    type_name=models.CharField(max_length=50)

class tbl_productcategory(models.Model):
      productcategory_name=models.CharField(max_length=50)
      type=models.ForeignKey('tbl_type',on_delete=models.CASCADE,null=True)


