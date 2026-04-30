from django.urls import path
from Guest import views
app_name='Guest'
urlpatterns = [
        path('UserReg/',views.UserReg,name='UserReg'),
        path('Login/',views.Login,name='Login'),
        path('Ajaxplace/',views.Ajaxplace,name="Ajaxplace"),
        path('SellerReg/',views.SellerReg,name="SellerReg"),
        path('DoctorReg/',views.DoctorReg,name="DoctorReg"),
        path('',views.index,name="index"),
        path('about/',views.about,name="about"),
        path('forgotpassword/',views.forgotpassword,name="forgotpassword"),
        path('otp/',views.otp,name="otp"),
        path('newpass/',views.newpass,name="newpass"),

]
  