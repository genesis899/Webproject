from django.db import models
from Admin.models import *
from Guest.models import *
# Create your models here.

class tbl_product(models.Model):
    product_name=models.CharField(max_length=30)
    product_details=models.CharField(max_length=30)
    product_price=models.CharField(max_length=30)
    product_type=models.ForeignKey(tbl_type,on_delete=models.CASCADE,null=True)
    brand=models.ForeignKey(tbl_brand,on_delete=models.CASCADE)
    product_status=models.IntegerField(default=0)
    productcategory=models.ForeignKey(tbl_productcategory,on_delete=models.CASCADE)
    product_photo=models.FileField(upload_to="Asssets/Product/")
    seller = models.ForeignKey(tbl_seller, on_delete=models.CASCADE)

class tbl_stock(models.Model):
    stock_qnty=models.IntegerField()
    stock_date=models.DateField(auto_now_add=True)
    product=models.ForeignKey(tbl_product,on_delete=models.CASCADE)