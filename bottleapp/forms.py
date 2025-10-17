from django.forms import ModelForm

from bottleapp.models import *

class AddGiftForm(ModelForm):
    class Meta:
        model = GiftModel
        fields = '__all__'