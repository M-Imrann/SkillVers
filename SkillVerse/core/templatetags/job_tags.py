from django import template


register = template.Library()


@register.filter
def highlight_budget(budget):
    if budget >= 500:
        return f"<strong style='color:green;'>${budget} (Premium)</strong>"
    return f"${budget}"
