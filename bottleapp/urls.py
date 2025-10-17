from django.urls import path

from bottleapp.views import *

urlpatterns = [
    path('', LoginView.as_view(), name='login'),
    path('admindash', AdminDashView.as_view(), name='admindash'),
    path('manageuser', ManageUser.as_view(), name='manageuser'),
    path('managegift', ManageGiftView.as_view(), name='managegift'),
    path('addgift', AddGiftView.as_view(), name='addgift'),
    path('approve/<int:id>', ApproveUser.as_view(), name='approve'),
    path('reject/<int:id>', RejectUser.as_view(), name='approve'),


# ///////////////////////////////////////////////  API  ////////////////////////////////////////////////

path('api/login', LoginPageAPI.as_view(), name='loginapi'),
path('api/register', UserReg_api.as_view(), name='register'),
path('api/profile/<int:pk>', ViewProfileAPI.as_view(), name='profile'),
path('api/gifts/', ViewGiftsApi.as_view(), name='profile'),
]

