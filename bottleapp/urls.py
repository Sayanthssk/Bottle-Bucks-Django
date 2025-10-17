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
path('api/gifts/', ViewGiftsApi.as_view(), name='gifts'),
path('api/profile/<int:pk>', ViewProfileAPI.as_view(), name='profile'),
path('api/account/<int:lid>', AddAccountapi.as_view(), name='account'),
path('api/viewreward/<int:lid>', ViewReward.as_view(), name='viewreward'),
path('api/Viewaccount/<int:lid>', ViewAccountApi.as_view(), name='viewreward'),
path('api/redeem/<int:user_id>/<int:gift_id>/', RedeemGiftAPI.as_view(), name='redeem_gift'),
path('api/creditpoints/', CreditPointsAPIView.as_view(), name='creditpoints'),



]

