from  django.urls import path
from User import views
app_name= 'User'
urlpatterns = [

    path('Home/',views.Home,name='Home'),

    path('Myprofile/',views.Myprofile,name='Myprofile'),
    path('Editprofile/',views.Editprofile,name='Editprofile'),
    path('Changepass/',views.Changepass,name='Changepass'),

    path('Complaint/',views.Complaint,name='Complaint'),

    path('Viewproducts/',views.Viewproducts,name='Viewproducts'),
    path('AjaxProduct/',views.AjaxProduct,name="AjaxProduct"),
    path('AjaxProductByCategory/',views.AjaxProductByCategory,name="AjaxProductByCategory"),
    path('AddCart/<int:pid>',views.AddCart,name="AddCart"),

    path('Viewinfo/',views.Viewinfo,name='Viewinfo'),

    path('Viewdoctor/',views.Viewdoctor,name='Viewdoctor'),
    path('AjaxDoc/',views.AjaxDoc,name="AjaxDoc"),


    path('Request/<int:id>',views.Request,name='Request'),

    path('Mycart/',views.Mycart,name='Mycart'),

    path('DelCart/<int:did>/', views.DelCart, name='DelCart'),

    path('CartQty/', views.CartQty, name='CartQty'),
      path('Booking/', views.Booking, name='Booking'),

    path("payment/",views.payment,name="payment"),

    path('loader/',views.loader, name='loader'),

    path('paymentsuc/',views.paymentsuc, name='paymentsuc'),

    path('MyRequest/',views.MyRequest, name='MyRequest'),

    path("reqPayment/<int:did>",views.reqPayment,name="reqPayment"),

    path('logout/',views.logout,name='logout'),
    path('rating/<int:mid>',views.rating,name="rating"),  
    path('ajaxstar/',views.ajaxstar,name="ajaxstar"),
    path('starrating/',views.starrating,name="starrating"),

    path('AjaxProductcategory/',views.AjaxProductcategory,name="AjaxProductcategory"),





]