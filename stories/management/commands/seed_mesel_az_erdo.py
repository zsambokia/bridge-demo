from django.core.management.base import BaseCommand
from stories.models import Character, Story


class Command(BaseCommand):
    help = "Idempotently creates development data for Mesél az erdő."

    def handle(self, *args, **options):
        names = {
            "Makk Marci": "Egy kíváncsi mókus az öreg tölgyfa odvában.",
            "Boglárka": "Barátságos erdei bagoly, aki jól ismeri az ösvényeket.",
        }
        characters = []
        for name, description in names.items():
            character, _ = Character.objects.update_or_create(name=name, defaults={"description": description, "is_active": True})
            characters.append(character)
        story, _ = Story.objects.update_or_create(
            title="A titkos ösvény", defaults={"content": "Marci és Boglárka új ösvényt fedez fel az erdőben.", "status": Story.Status.DRAFT}
        )
        story.characters.set(characters)
        self.stdout.write(self.style.SUCCESS("Development seed completed."))
