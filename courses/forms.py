from django import forms

from .models import Course, Comment

class CourseForm(forms.ModelForm):
    slug = forms.SlugField(label='Название URL', widget=forms.TextInput(), required=True)
    title = forms.CharField(label='Название курса:', required=True, widget=forms.TextInput())
    desc = forms.CharField(label='Описание курса:', required=True, widget=forms.Textarea)
    image = forms.ImageField(label='Загрузить фото', required=False, widget=forms.FileInput)

    class Meta:
        model = Course
        fields = ['slug', 'title', 'desc', 'image']


class CommentForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(CommentForm, self).__init__(*args,**kwargs)
        self.fields['avtor'].widget=forms.HiddenInput()
        self.fields['lesson'].widget=forms.HiddenInput()
    
    text = forms.CharField(label='Сообщение:', required=True, widget=forms.Textarea)

    

    class Meta:
        model = Comment
        fields = ['text', 'avtor', 'lesson']