import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.core.mail import send_mail
from tracker.models import Product, Price, PriceAlert


def check_alerts():
    """چک کردن هشدارهای قیمت"""
    
    alerts = PriceAlert.objects.filter(is_active=True)
    
    for alert in alerts:
        # آخرین قیمت محصول
        latest_price = alert.product.prices.order_by('-checked_at').first()
        
        if latest_price and latest_price.price <= alert.target_price:
            print(f"🔔 هشدار! {alert.product.name}")
            print(f"   قیمت هدف: {alert.target_price:,}")
            print(f"   قیمت فعلی: {latest_price.price:,}")
            print(f"   ایمیل: {alert.email}")
            
            # ارسال ایمیل
            send_price_alert(alert, latest_price)
            
            # غیرفعال کردن هشدار
            alert.is_active = False
            alert.save()


def send_price_alert(alert, price):
    """ارسال ایمیل هشدار"""
    
    subject = f"🔔 هشدار قیمت: {alert.product.name}"
    
    message = f"""
سلام!

قیمت محصول مورد نظر شما کاهش یافت:

محصول: {alert.product.name}
قیمت هدف شما: {alert.target_price:,} تومان
قیمت فعلی: {price.price:,} تومان
فروشگاه: {price.shop_name}

لینک خرید:
{alert.product.torob_url}

با تشکر
ردیاب قیمت ترب
"""
    
    try:
        send_mail(
            subject=subject,
            message=message,
            from_email='noreply@example.com',
            recipient_list=[alert.email],
            fail_silently=False,
        )
        print(f"   ✓ ایمیل ارسال شد")
    except Exception as e:
        print(f"   ✗ خطا در ارسال ایمیل: {e}")


if __name__ == "__main__":
    check_alerts()