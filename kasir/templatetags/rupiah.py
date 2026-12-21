from django import template

register = template.Library()


@register.filter
def rupiah(nilai):
    """Mengubah angka 25000 menjadi 'Rp 25.000'."""
    try:
        return "Rp " + f"{int(nilai):,}".replace(",", ".")
    except (TypeError, ValueError):
        return "Rp 0"
