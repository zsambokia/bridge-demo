from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from stories.models import Character, Story


class AdminTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_superuser("admin", "admin@example.com", "test-password")
        self.character = Character.objects.create(name="Makk Marci")
        self.story = Story.objects.create(title="A titkos ösvény")
        self.story.characters.add(self.character)

    def test_admin_login_is_available(self):
        self.assertEqual(self.client.get(reverse("admin:login")).status_code, 200)

    def test_superuser_can_log_in_and_access_registered_model_lists(self):
        self.assertTrue(self.client.login(username="admin", password="test-password"))
        response = self.client.get(reverse("admin:index"))
        self.assertContains(response, "Szereplők")
        self.assertContains(response, "Mesék")
        self.assertEqual(self.client.get(reverse("admin:stories_character_changelist")).status_code, 200)
        self.assertEqual(self.client.get(reverse("admin:stories_story_changelist")).status_code, 200)
