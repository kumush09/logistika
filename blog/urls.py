from django.urls import path
from .views import *
urlpatterns = [
    path('',index,name='index'),
    path('about/',about,name='about'),
    path('contact/',contact,name='contact'),
    path('feature/',feature,name='feature'),
    path('price/',price,name='price'),
    path('quote/',quote,name='quote'),
    path('service/',service,name='service'),
    path('team/',team,name='team'),
    path('testimonial/',testimonial,name='testimonial'),
    path('404/',raqam,name='404'),
    path('detail/',detail,name='detail'),
    path('login/',login_view,name='login'),
    path('logout/',logout_view,name='logout'),
    path("forgot-password/", forgot_password, name="forgot_password"),
    path("new-password/", new_password, name="new_password"),
    path("change_password",change_password,name="change_password"),
]