from  django.urls import path
from Doctor import views
app_name= 'Doctor'
urlpatterns = [
    path('Home/',views.Home,name='Home'),
    path('Myprofile/',views.Myprofile,name='Myprofile'),
    path('Editprofile/',views.Editprofile,name='Editprofile'),
    path('Changepass/',views.Changepass,name='Changepass'),

    path('Addinfo/',views.Addinfo,name='Addinfo'),
    path('delinfo/<int:did>',views.delinfo,name='delinfo'),

    path('Viewrequest/',views.Viewrequest,name='Viewrequest'),
    path('acceptrequest/<int:acp>',views.acceptrequest,name='acceptrequest'),
    path('rejectrequest/<int:rej>',views.rejectrequest,name='rejectrequest'),

    path('AddAmount/<int:amt>',views.AddAmount,name='AddAmount'),



    path('logout/',views.logout,name='logout'),






]