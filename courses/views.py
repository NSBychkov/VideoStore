from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView, CreateView

from .models import Course, Lesson, Comment
from .forms import CourseForm, CommentForm
from cloudipsp import Api, Checkout
import time
import json

secret_key = 'test'


def callback_payment(request):
    if request.method == 'POST':
        data = json.load(request.POST)

        print(data)


def tarrifsPage(request):
    api = Api(merchant_id=1396424,
              secret_key=secret_key)
    checkout = Checkout(api=api)
    data = {
        "currency": "USD",
        "amount": 1500,
        "order_desc": "Покупка подписки на сайте",
        "order_id": str(time.time()),
        "merchant_data": 'example@itproger.com'
    }
    url = checkout.url(data).get('checkout_url')
    return render(request, 'courses/tarrifs.html', {'title': 'Тарифы на сайте', 'url': url})


class HomePage(ListView):
    model = Course
    template_name = 'courses/home.html'
    context_object_name = 'courses'
    ordering = ['-id']

    def get_context_data(self, *, object_list=None, **kwargs):
        ctx = super(HomePage, self).get_context_data(**kwargs)
        ctx['title'] = 'Главная страница сайта'
        return ctx


class CourseDetailPage(DetailView):
    model = Course
    template_name = 'courses/course-detail.html'

    def get_context_data(self, *, object_list=None, **kwargs):
        ctx = super(CourseDetailPage, self).get_context_data(**kwargs)
        course = Course.objects.filter(slug=self.kwargs['slug']).first()
        ctx['title'] = course
        ctx['lessons'] = Lesson.objects.filter(course=course).order_by('number')
        return ctx
    
    def form_valid(self, form):
        form.instance.avtor = self.request.user
        return super().form_valid(form)


class LessonDetailPage(DetailView):
    model = Course
    template_name = 'courses/lesson-detail.html'

    def get_context_data(self, *, object_list=None, **kwargs):
        ctx = super(LessonDetailPage, self).get_context_data(**kwargs)
        course = Course.objects.filter(slug=self.kwargs['slug']).first()
        lesson = Lesson.objects.filter(slug=self.kwargs['lesson_slug']).first()
        comments = Comment.objects.filter(lesson=lesson)

        comform = CommentForm()

        lesson.video = lesson.video.split("=")[1]

        ctx['title'] = lesson
        ctx['lesson'] = lesson
        ctx['comform'] = comform
        ctx['comments'] = comments
        return ctx

    def post(self, request, *args, **kwargs):

        lesson = Lesson.objects.filter(slug=self.kwargs['lesson_slug']).first()

        post = request.POST.copy()
        post['avtor'] = request.user
        post ['lesson'] = lesson
        request.POST = post

        form = CommentForm(request.POST)
        if form.is_valid():
            form.save()
            url = self.kwargs['slug'] + '/' + self.kwargs['lesson_slug']
            return redirect('/course/' + url)


class CourseCreatePage(CreateView):
    template_name = 'courses/add-course.html'
    form_class = CourseForm

    def get_context_data(self, *, object_list=None, **kwargs):
        ctx = super(CourseCreatePage, self).get_context_data(**kwargs)
        ctx['title'] = 'Добавление нового курса'
        return ctx

