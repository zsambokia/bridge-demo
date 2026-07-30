from django.db import models


class Character(models.Model):
    name = models.CharField("név", max_length=120, unique=True)
    description = models.TextField("leírás", blank=True)
    is_active = models.BooleanField("aktív", default=True)
    created_at = models.DateTimeField("létrehozva", auto_now_add=True)
    updated_at = models.DateTimeField("frissítve", auto_now=True)

    class Meta:
        verbose_name = "szereplő"
        verbose_name_plural = "szereplők"
        ordering = ("name",)

    def __str__(self) -> str:
        return self.name


class Story(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", "Piszkozat"
        PUBLISHED = "published", "Közzétéve"

    title = models.CharField("cím", max_length=200, unique=True)
    content = models.TextField("mese", blank=True)
    status = models.CharField("állapot", max_length=16, choices=Status.choices, default=Status.DRAFT)
    characters = models.ManyToManyField(Character, verbose_name="szereplők", related_name="stories", blank=True)
    created_at = models.DateTimeField("létrehozva", auto_now_add=True)
    updated_at = models.DateTimeField("frissítve", auto_now=True)

    class Meta:
        verbose_name = "mese"
        verbose_name_plural = "mesék"
        ordering = ("-updated_at", "title")

    def __str__(self) -> str:
        return self.title
