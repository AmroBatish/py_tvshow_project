from django.shortcuts import render, redirect
from .models import Show

def index(request):
    shows = Show.objects.all()
    return render(request, 'index.html', {'shows': shows})

def new(request):
    return render(request, 'new.html')

def create(request):
    if request.method == "POST":
        title = request.POST.get('title')
        network = request.POST.get('network')
        release_date = request.POST.get('release_date')
        description = request.POST.get('description')

        # إنشاء عرض جديد وتخزينه في قاعدة البيانات
        new_show = Show(title=title, network=network, release_date=release_date, description=description)
        new_show.save()

        return redirect('index')
    return render(request, 'new.html')

def show(request, id):
    show = Show.objects.get(id=id)
    return render(request, 'show.html', {'show': show})

def edit(request, id):
    show = Show.objects.get(id=id)
    return render(request, 'edit.html', {'show': show})

def update(request, id):
    if request.method == "POST":
        title = request.POST.get('title')
        network = request.POST.get('network')
        release_date = request.POST.get('release_date')
        description = request.POST.get('description')

        show = Show.objects.get(id=id)
        show.title = title
        show.network = network
        show.release_date = release_date
        show.description = description
        show.save()

        return redirect('show', id=show.id)
    show = Show.objects.get(id=id)
    return render(request, 'edit.html', {'show': show})

def destroy(request, id):
    show = Show.objects.get(id=id)
    show.delete()
    return redirect('index')
