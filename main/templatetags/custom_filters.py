from django import template

register = template.Library()

@register.filter
def apply_discount(price, discount):
    if discount:
        return price * (1 - discount / 100)
    return price