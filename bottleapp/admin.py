from django.contrib import admin

from bottleapp.models import *

# Register your models here.
admin.site.register(LoginModel)
admin.site.register(UserModel)
admin.site.register(GiftModel)
admin.site.register(AccountModel)
admin.site.register(ClaimProduct)
admin.site.register(ClaimPointAccount)