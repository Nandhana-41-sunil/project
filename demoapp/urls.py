from django.urls import path
from.import views


urlpatterns = [
    path('',views.index, name=''),
    path('table/',views.table,name='table'),
    path('login/',views.login,name='login'),
    path('cellularRegistration/',views.cellularRegistration,name='cellularRegistration'),
    path('Drregistration/',views.drregistration,name='Drregistration.html'),
    path('product/',views.product,name='product.html'),
    path('Drappoinment/',views.Drappoinment,name='Drappoinment.html'),
    path('productdetails/',views.productdetails,name='productdetails'),
    path('loginpg/',views.loginpg,name='loginpg'),
    path('profile/',views.profile,name='profile'),
    path('logout/',views.logout,name='logout'),

    path('Vlog/',views.addVlog,name='Vlog'),
    path('Vlogpage/',views.Vlogpage,name='Vlogpage'),
    path('Myvlogs/',views.Myvlogs,name='Myvlogs'),
    path('deletemypost/',views.deletemypost,name='deletemypost'),
    path('comment/',views.comment,name='comment'),
    path('commentpage/',views.commentpage,name='commentpage'),

    path('blog/',views.blog1,name='blog'),
    path('blogtable/',views.blogtable,name='blogtable'),
    path('myblogs/',views.myblogs,name="myblogs"),
    path('deleteblogs/',views.deleteblogs,name='deleteblogs'),
    path('blogcomments/',views.blogcomments,name='blogcomments')

]