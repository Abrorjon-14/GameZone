from django.contrib import admin
from .models import Game, GameCompany

admin.site.register(GameCompany)
@admin.register(Game)
class GameAdmin(admin.ModelAdmin):

    @admin.display(ordering='title', description='Description')
    def short_description(self, obj):
        if len(obj.description) <= 30:
            return obj.description
        else:
            return obj.description[:30] + '...'

    list_display = ['title','company' ,'short_description',]
    search_fields = ['title']
    prepopulated_fields = {'slug':('title',)}
    list_filter = ['status','company']
    list_per_page = 10
