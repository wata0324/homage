from django import forms
from .models import Homage
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
class HomageForm(forms.ModelForm):
    class Meta:
        model = Homage
        fields = ['song', 'literature', 'relation', 'description']
        labels = {
            'song': '楽曲名',
            'literature': '文学作品名',
            'relation': '関係種別',
            'description': 'Supplement (オマージュの詳細)',
        }
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
class SignupForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        # どのモデルを使うか
        model = User
        # フォームに表示するフィールドを指定
        fields = ('username', 'email')