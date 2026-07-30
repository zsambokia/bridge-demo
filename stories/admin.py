from django.contrib import admin
from .models import Character, Story


@admin.register(Character)
class CharacterAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active", "created_at", "updated_at")
    search_fields = ("name", "description")
    list_filter = ("is_active",)
    ordering = ("name",)
    readonly_fields = ("created_at", "updated_at")


@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "character_list", "updated_at")
    search_fields = ("title", "content", "characters__name")
    list_filter = ("status", "characters")
    ordering = ("-updated_at", "title")
    readonly_fields = ("created_at", "updated_at")
    filter_horizontal = ("characters",)

    @admin.display(description="Szereplők")
    def character_list(self, story: Story) -> str:
        return ", ".join(character.name for character in story.characters.all())
