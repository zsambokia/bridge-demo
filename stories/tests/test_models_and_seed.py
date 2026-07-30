from io import StringIO
from django.core.management import call_command
from django.test import TestCase
from stories.models import Character, Story


class ModelAndSeedTests(TestCase):
    def test_models_have_human_readable_strings(self):
        character = Character.objects.create(name="Makk Marci")
        story = Story.objects.create(title="A titkos ösvény")
        story.characters.add(character)
        self.assertEqual(str(character), "Makk Marci")
        self.assertEqual(str(story), "A titkos ösvény")

    def test_seed_is_idempotent(self):
        call_command("seed_mesel_az_erdo", stdout=StringIO())
        call_command("seed_mesel_az_erdo", stdout=StringIO())
        self.assertEqual(Character.objects.count(), 2)
        self.assertEqual(Story.objects.count(), 1)
