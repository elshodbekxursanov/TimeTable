from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

from .models import Schedule, Course, Teacher, Group
from datetime import date

import pandas as pd

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import ScheduleSerializer

import qrcode
import io
import base64
from django.http import HttpResponse



def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        password2 = request.POST.get("password2")

        if password != password2:
            return render(request, 'register.html', {'error': "Parollar mos emas"})

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': "Bunday user mavjud"})

        User.objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'register.html')


def home_view(request):
    if request.user.is_authenticated:
        return redirect('schedule')
    return render(request, "home.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)

            if user.is_superuser:
                return redirect('admin:index')

            if hasattr(user, 'student'):
                return redirect('my_schedule')

            return redirect('schedule')

        return render(request, 'login.html', {'error': 'Login yoki parol xato'})

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')



@login_required
def schedule_view(request):
    today = date.today()
    schedules = Schedule.objects.filter(date=today)
    return render(request, 'schedule.html', {'schedules': schedules})


@login_required
def monitor_view(request):
    schedules = Schedule.objects.all().order_by('-date')
    return render(request, 'monitor.html', {'schedules': schedules})


@login_required
def calendar_view(request):
    return render(request, 'calendar.html')


@login_required
def add_schedule(request):
    if request.method == "POST":
        Schedule.objects.create(
            course_id=request.POST.get('course'),
            teacher_id=request.POST.get('teacher'),
            group_id=request.POST.get('group'),
            room=request.POST.get('room'),
            start_time=request.POST.get('start'),
            end_time=request.POST.get('end'),
            date=request.POST.get('date')
        )
        return redirect('schedule')

    return render(request, 'add.html', {
        'courses': Course.objects.all(),
        'teachers': Teacher.objects.all(),
        'groups': Group.objects.all(),
    })


@login_required
def my_schedule(request):
    student = getattr(request.user, 'student', None)

    if not student:
        return redirect('schedule')

    schedules = Schedule.objects.filter(group=student.group)
    return render(request, 'my_schedule.html', {'schedules': schedules})


@login_required
def upload_excel(request):
    if request.method == "POST":
        file = request.FILES.get('file')

        if file:
            df = pd.read_excel(file)

            for _, row in df.iterrows():
                Schedule.objects.create(
                    course_id=1,
                    teacher_id=1,
                    group_id=1,
                    room=row.get('room'),
                    start_time=row.get('start'),
                    end_time=row.get('end'),
                    date=row.get('date')
                )

            return redirect('schedule')

    return render(request, 'upload.html')



def qr_page(request):

    qr_image = None

    link = request.GET.get("link")

    if link:
        qr = qrcode.make(link)

        buffer = io.BytesIO()
        qr.save(buffer, format="PNG")
        buffer.seek(0)

        qr_image = base64.b64encode(buffer.getvalue()).decode()

    return render(request, "qr.html", {"qr_image": qr_image})



@api_view(['GET'])
def schedule_api(request):
    data = Schedule.objects.all()
    serializer = ScheduleSerializer(data, many=True)
    return Response(serializer.data)