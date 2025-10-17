from django.shortcuts import render, redirect
from django.views import View

from bottleapp.forms import AddGiftForm
from bottleapp.models import LoginModel

# Create your views here.

class LoginView(View):
    def get(self, request):
        return render(request, 'Login.html')
    def post(self, request):
        username = request.POST['username']
        password = request.POST['password']

        try:
            login_obj = LoginModel.objects.get(
                username=username, 
                password=password   
            )
            request.session['login_id'] = login_obj.id

            if login_obj.usertype == 'admin':
                return redirect('/admindash')
            elif login_obj.usertype == 'Owner':
                return redirect('/ownerdash')
            elif login_obj.usertype == 'Workshop':
                return redirect('/workdash')

        except LoginModel.DoesNotExist:
            return redirect('login')
    
class AdminDashView(View):
    def get(self, request):
        return render(request, 'adminDash.html')
    

class ManageUser(View):
    def get(self, request):
        c = UserModel.objects.all()
        return render(request, 'manageuser.html', {'c':c})
    
class ApproveUser(View):
    def get(self, request, id):
        c = UserModel.objects.get(id=id)
        c.LOGINID.usertype = "USER"
        c.LOGINID.save()
        return redirect('/manageuser')
    
    
class RejectUser(View):
    def get(self, request, id):
        c = UserModel.objects.get(id=id)
        c.LOGINID.usertype = "Rejected"
        c.LOGINID.save()
        return redirect('/manageuser')
    

class ManageGiftView(View):
    def get(self, request):
        c = GiftModel.objects.all()
        return render(request, 'managegift.html',{'products':c})
    

class AddGiftView(View):
    def get(self, request):
        return render(request, 'addgift.html')
    def post(self, request):
        c = AddGiftForm(request.POST, request.FILES)
        if c.is_valid():
            c.save()
            return redirect('/managegift')

    

# ////////////////////////////////////////////////////  API   /////////////////////////////////


from django.contrib.auth.hashers import make_password
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializer import *
from rest_framework import status
from rest_framework.status import (
    HTTP_200_OK,
    HTTP_400_BAD_REQUEST,
    HTTP_401_UNAUTHORIZED
)



class LoginPageAPI(APIView):
    def post(self, request):
        print("####################")
        response_dict = {}

        # Get data from the request
        username = request.data.get("username")
        password = request.data.get("password")
        print("$$$$$$$$$$$$$$",username)
        # Validate input
        if not username or not password:
            response_dict["message"] = "failed"
            return Response(response_dict, status=HTTP_400_BAD_REQUEST)

        # Fetch the user from LoginTable
        t_user = LoginModel.objects.filter(username=username, password=password).first()
        print("%%%%%%%%%%%%%%%%%%%%", t_user)

        if not t_user:
            response_dict["message"] = "failed"
            return Response(response_dict, status=HTTP_401_UNAUTHORIZED)

        else:
            response_dict["message"] = "success"
            response_dict["login_id"] = t_user.id
            response_dict["UserType"] = t_user.usertype

            return Response(response_dict, status=HTTP_200_OK)
        

class UserReg_api(APIView):
    def post(self, request):
        print("###################", request.data)

        user_serial = UserSerializer(data=request.data)
        login_serial = Login_Serializer(data=request.data)

        data_valid = user_serial.is_valid()
        login_valid = login_serial.is_valid()

        if data_valid and login_valid:
            login_profile = login_serial.save(usertype='Pending')

            # Assign the login profile to the UserTable and save the UserTable
            user_serial.save(LOGINID=login_profile)

            # Return the serialized user data in the response
            return Response(user_serial.data, status=status.HTTP_201_CREATED)

        return Response({
            'login_error': login_serial.errors if not login_valid else None,
            'user_error': user_serial.errors if not data_valid else None
        }, status=status.HTTP_400_BAD_REQUEST)
    

class ViewProfileAPI(APIView):
    def get(self, request, pk):
        print("###################", pk)

        try:
            user_obj = UserModel.objects.get(LOGINID=pk)
            user_serial = UserSerializer(user_obj)

            return Response(user_serial.data, status=status.HTTP_200_OK)

        except UserModel.DoesNotExist:
            return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND) 
        
class ViewGiftsApi(APIView):
    def get(self, request):
        c = GiftModel.objects.all()
        serializer = GiftSerializer(c, many=True)
        return Response(serializer.data, status=HTTP_200_OK)
    

class AddAccountapi(APIView):
    def post(self, request, lid):
        c = UserModel.objects.get(LOGINID__id = lid)
        d = AddAccountSerializer(data=request.data)
        if d.is_valid():
            d.save(USERID=c)
            return Response(d.data, status=HTTP_200_OK)
        return Response(d.data, status=HTTP_400_BAD_REQUEST)