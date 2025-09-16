from django.db import models

#create your Models here
class Recipe(models.Model):
    class Category(models.TextChoices):
        BREAKFAST = "Breakfast", "Breakfast"
        LUNCH = "Lunch", "Lunch"
        DINNER = "Dinner", "Dinner"

    title = models.CharField(max_length=200)
    category = models.CharField(
        max_length=100,
        choices=Category.choices,
        default=Category.BREAKFAST
    )
    ingredients = models.TextField(help_text="List ingredients separated by commas")
    instructions = models.TextField()
    recipe_id = models.IntegerField()

    def __str__(self):
        return self.title
