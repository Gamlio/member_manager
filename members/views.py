from django.shortcuts import render

# Create your views here.
# members/views.py
from django.shortcuts import render, redirect
from .models import Member
from .forms import MemberForm

def index(request):
    members = Member.objects.all().order_by('lastname')
    return render(request, 'members/index.html', {'members': members})

def add_member(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = MemberForm()
    return render(request, 'members/add.html', {'form': form})