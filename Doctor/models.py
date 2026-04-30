from django.db import models
from Guest.models import *
# Create your models here.

class tbl_info(models.Model):
    info_content=models.CharField(max_length=50)
    info_file=models.FileField(upload_to="Assets/Doctor/")
    doctor_id=models.ForeignKey(tbl_doctor,on_delete=models.CASCADE)