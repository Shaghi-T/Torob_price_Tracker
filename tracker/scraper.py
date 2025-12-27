import os
import sys
import django
import requests

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from tracker.models import Product, Price

# Session با کوکی
session = requests.Session()
session.headers.update({
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'fa-IR,fa;q=0.9,en;q=0.8',
    'Referer': 'https://torob.com/',
})

# اول صفحه اصلی رو بزن برای کوکی
session.get('https://torob.com/')


def search_torob(query):
    url = "https://api.torob.com/v4/base-product/search/"
    params = {'q': query, 'page': 0}
    
    response = session.get(url, params=params)
    response.raise_for_status()
    return response.json()


def search_and_save(query):
    result = search_torob(query)
    
    if not result.get('results'):
        print("No products found")
        return
    
    for item in result['results']:
        torob_url = 'https://torob.com' + item.get('web_client_absolute_url', '')
        
        product, created = Product.objects.get_or_create(
            torob_url=torob_url,
            defaults={
                'name': item.get('name1', ''),
                'image_url': item.get('image_url', '')
            }
        )
        
        if created:
            print(f"+ New: {product.name}")
        else:
            print(f"= Exists: {product.name}")
        
        shop_name = item.get('shop_text', '').replace('در ', '')
        price_value = item.get('price', 0)
        
        if price_value:
            Price.objects.create(
                product=product,
                shop_name=shop_name,
                price=price_value
            )
            print(f"  Price: {price_value:,}")


if __name__ == "__main__":
    search_and_save("کاغذ اوریگامی")