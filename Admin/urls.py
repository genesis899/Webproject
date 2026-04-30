from django.urls import path
from Admin import views
app_name='Admin'
urlpatterns = [

        path('AdminReg/',views.AdminReg,name='AdminReg'),

        path('District/',views.District,name='District'),
        path('deldistrict/<int:did>',views.deldistrict,name='deldistrict'),
        path('editdistrict/<int:eid>',views.editdistrict,name='editdistrict'),

        path('Category/',views.Category,name='Category'),
        path('delcategory/<int:did>',views.delcategory,name='delcategory'),
        path('editcategory/<int:eid>',views.editcategory,name='editcategory'),

        path('Productcategory/',views.Productcategory,name='Productcategory'),
        path('delproductcategory/<int:did>',views.delproductcategory,name='delproductcategory'),
        path('editproductcategory/<int:eid>',views.editproductcategory,name='editproductcategory'),

        path('Place/',views.Place,name='place'),
        path('delplace/<int:did>',views.delplace,name='delplace'),
        path('editplace/<int:eid>',views.editplace,name='editplace'),

        path('Subcategory/',views.Subcategory,name='Subcategory'),
        
        path('Home/',views.Home,name='Home'),

        path('Viewprofile/',views.Viewprofile,name='Viewprofile'),

        path('Brand/',views.Brand,name='Brand'),
        path('delbrand/<int:did>',views.delbrand,name='delbrand'),
        path('editbrand/<int:eid>',views.editbrand,name='editbrand'),

        path('Type/',views.Type,name='Type'),
        path('deltype/<int:did>',views.deltype,name='deltype'),
        path('edittype/<int:eid>',views.edittype,name='edittype'),

        path('Seller/',views.Seller,name='Seller'),
        path('acceptseller/<int:acp>',views.acceptseller,name='acceptseller'),
        path('rejectseller/<int:rej>',views.rejectseller,name='rejectseller'),

        path('User/',views.User,name='User'),
        path('acceptuser/<int:acp>',views.acceptuser,name='acceptuser'),
        path('rejectuser/<int:rej>',views.rejectuser,name='rejectuser'),

        path('Doctor/',views.Doctor,name='Doctor'),
        path('acceptdoctor/<int:acp>',views.acceptdoctor,name='acceptdoctor'),
        path('rejectdoctor/<int:rej>',views.rejectdoctor,name='rejectdoctor'),

        path('Viewproducts/',views.Viewproducts,name='Viewproducts'),
        path('acceptviewproduct/<int:acp>',views.acceptviewproduct,name='acceptviewproduct'),
        path('rejectviewproducts/<int:rej>',views.rejectviewproducts,name='rejectviewproducts'),

        path('Logout/',views.Logout,name='Logout'),




   

]
