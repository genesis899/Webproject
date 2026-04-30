from  django.urls import path
from Seller import views
app_name= 'Seller'
urlpatterns = [
    path('Home/',views.Home,name='Home'),
    path('Myprofile/',views.Myprofile,name='Myprofile'),
    path('Editprofile/',views.Editprofile,name='Editprofile'),
    path('Changepass/',views.Changepass,name='Changepass'),
    path('Addproduct/',views.Addproduct,name='Addproduct'),
    path('addstock/<int:pid>/',views.addstock,name='addstock'),
    path('logout/',views.logout,name='logout'),

    path('AjaxCategory/', views.AjaxCategory, name='AjaxCategory'),
]