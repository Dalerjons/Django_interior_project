from django import template
from design.models import Category, FavoriteCinema

register = template.Library()


@register.simple_tag()
def get_categories():  # We will use this function to decrease line of code but use it wherever I want
    return Category.objects.all()


# Function will return favorite designs

@register.simple_tag()
def get_favorite_cinema(user):
    favs = FavoriteCinema.objects.filter(user=user)
    cinema = [i.cinema for i in favs]
    return cinema



