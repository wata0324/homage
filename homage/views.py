from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q 
from .models import Song, Bunngaku, Homage 
from .forms import HomageForm 
from django.contrib.auth import login 
from .forms import SignupForm 

def kyoku(request):
    songs = Song.objects.all().order_by('title') 
    query = request.GET.get('q')

    if query:
        search_by_title = Song.objects.filter(title__icontains=query)
        search_by_album = Song.objects.filter(album__icontains=query)
        songs = (search_by_title | search_by_album).distinct().order_by('title')
        
    context = {
        'song_list': songs,
        'query': query,
        'title_text': '曲のリストです', 
    }
    return render(request, 'homage/song_list.html', context)


def song_detail(request, pk):
    song = get_object_or_404(Song, pk=pk)
    homage_list = song.related_homages.all() 

    context = {
        'song': song,
        'homage': homage_list,
    }
    return render(request, 'homage/song_detail.html', context)


def homage_create(request):
    if request.method == 'POST':
        form = HomageForm(request.POST)
        if form.is_valid():
            new_homage = form.save() 
            return redirect('homage:song_detail', pk=new_homage.song.pk)
            
        else:
            context = {
                'form': form,
                'page_title': '新規オマージュ登録',
            }
            return render(request, 'homage/homage_form.html', context)
    
    else: 
        form = HomageForm()
        context = {
            'form': form,
            'page_title': '新規オマージュ登録',
        }
        return render(request, 'homage/homage_form.html', context)


def bunngaku(request, pk):
    bunngaku = get_object_or_404(Bunngaku, pk=pk) 
    homage_list = Homage.objects.filter(literature=bunngaku) 
    
    context = {
        'bunngaku': bunngaku,
        'homage_list': homage_list,
    }
    return render(request, 'homage/bungaku_detail.html', context)


def update(request, pk):
    homage = get_object_or_404(Homage, pk=pk)
    
    if request.method == 'POST':
        if 'delete_button' in request.POST:
            song_pk = homage.song.pk
            homage.delete()
            return redirect('homage:song_detail', pk=song_pk)

        form = HomageForm(request.POST, instance=homage)
        if form.is_valid():
            updated_homage = form.save()
            return redirect('homage:song_detail', pk=updated_homage.song.pk)
            
    else: 
        form = HomageForm(instance=homage)
        
    context = {
        'form': form,
        'page_title': 'オマージュ情報編集',
        'homage': homage,
    }
    return render(request, 'homage/homage_form.html', context)


def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('homage:kyoku')
    else:
        form = SignupForm()
    
    return render(request, 'registration/signup.html', {'form': form})


def index(request):
    return render(request, 'homage/index.html')