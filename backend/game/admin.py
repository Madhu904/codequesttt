from django.contrib import admin
from .models import PlayerProfile, Level

@admin.register(PlayerProfile)
class PlayerProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'xp', 'rank', 'selected_language')

@admin.register(Level)
class LevelAdmin(admin.ModelAdmin):
    list_display = ('number', 'title', 'language', 'xp_reward')
    list_filter = ('language',)

# ...existing code...
from .models import PlayerProfile, Level, CompletedLevel

# ...existing code...

@admin.register(CompletedLevel)
class CompletedLevelAdmin(admin.ModelAdmin):
    list_display = ('player', 'level', 'completed_at')
    list_filter = ('level__language',)
# ...existing code...