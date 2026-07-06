from django.shortcuts import render, get_object_or_404
from .models import Game

# Create your views here.

def game_list(request):
    games = Game.published.all()
    query = request.GET.get('search')
    return render(request, 'games/game_list.html', {'games': games})

def game_detail(request,slug):
    game = get_object_or_404(Game.published, slug=slug)
    return render(request, 'games/game_detail.html', {'game': game})