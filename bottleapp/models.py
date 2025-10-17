from django.db import models

# Create your models here.

class LoginModel(models.Model):
    username = models.CharField(max_length=100, null=True, blank=True)
    password = models.CharField(max_length=100, null=True, blank=True)
    usertype = models.CharField(max_length=100, null=True, blank=True)

class UserModel(models.Model):
    LOGINID = models.ForeignKey(LoginModel, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    profileImage = models.FileField(upload_to='profile/', null=True, blank=True)
    email = models.CharField(max_length=100, null=True, blank=True)
    phone = models.IntegerField(null=True, blank=True)
    District = models.CharField(max_length=100, null=True, blank=True)
    city = models.CharField(max_length=100, null=True, blank=True)
    pin = models.IntegerField(null=True, blank=True)
    points = models.IntegerField(null=True, blank=True)


class GiftModel(models.Model):
    Giftname = models.CharField(max_length=100, null=True, blank=True)
    Description = models.TextField(null=True, blank=True)
    Points = models.IntegerField(null=True, blank=True)
    Quantity = models.IntegerField(null=True, blank=True)
    Image = models.FileField(upload_to='giftimage', null=True, blank=True)


class AccountModel(models.Model):
    accountno = models.CharField(max_length=100, null=True, blank=True)
    IFSC_code = models.CharField(max_length=100, null=True, blank=True)
    bank_name = models.CharField(max_length=100, null=True, blank=True)
    USERID = models.ForeignKey(UserModel, on_delete=models.CASCADE, null=True, blank=True)



class ClaimProduct(models.Model):
    USERID = models.ForeignKey(UserModel, on_delete=models.CASCADE, null=True, blank=True)
    PRODUCTID = models.ForeignKey(GiftModel, on_delete=models.CASCADE, null=True, blank=True)
    totalRewardSpend = models.IntegerField(null=True, blank=True)
    date = models.DateField(auto_now_add=True)


class ClaimPointAccount(models.Model):
    USERID = models.ForeignKey(UserModel,on_delete=models.CASCADE, null=True, blank=True)
    AccountId = models.ForeignKey(AccountModel, on_delete=models.CASCADE, null=True, blank=True)