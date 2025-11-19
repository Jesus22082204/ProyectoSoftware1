from django.db.models import F, Count
from datetime import date, timedelta
from apps.products.models import Product

def app_alerts():
    list_map = []

    current_date = date.today()
    deadline = current_date + timedelta(days=5)

    # Obtiene productos ya expirados
    expired_products = Product.objects.filter(expiration_date__lt=current_date)
    # Productos con stock bajo
    low_stock = Product.objects.filter(stock__lte=F('stock_min'))

    products_nearing_expiration = Product.objects.filter(
        expiration_date__gte=current_date,
        expiration_date__lte=current_date + timedelta(days=5)
    )

    if products_nearing_expiration.exists():
        list_map.append({
            'level': 'warning',
            'message': f'Hay {products_nearing_expiration.count()} producto(s) pronto a expirar',
            'icon': 'bi bi-exclamation-triangle',
        })

    if expired_products.exists():
        list_map.append({
            'level':'danger',
            'message':f'Hay {expired_products.count()} producto(s) expirados.',
            'icon':'bi bi-x-circle'
        })
    if low_stock.exists():
        list_map.append({
            'level': 'warning',
            'message': f'Hay {low_stock.count()} producto(s) con stock bajo',
            'icon': 'bi bi-exclamation-triangle',
        })



    return list_map