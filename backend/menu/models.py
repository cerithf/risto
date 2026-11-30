from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models


class MenuCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    display_order = models.PositiveIntegerField(
        default=0, help_text="Lower numbers appear first on the menu."
    )

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name_plural = "menu categories"

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    category = models.ForeignKey(
        MenuCategory,
        on_delete=models.PROTECT,
        related_name="items",
    )
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    price = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )
    is_vegetarian = models.BooleanField(default=False)
    is_vegan = models.BooleanField(default=False)
    is_gluten_free = models.BooleanField(default=False)
    is_available = models.BooleanField(
        default=True, help_text="Untick to hide the dish without deleting it."
    )

    class Meta:
        ordering = ["category__display_order", "name"]

    def __str__(self):
        return f"{self.name} (£{self.price})"

    def clean(self):
        # Model-level validation: runs in the admin and when full_clean() is called
        if self.is_vegan and not self.is_vegetarian:
            raise ValidationError("A vegan dish must also be marked vegetarian.")
