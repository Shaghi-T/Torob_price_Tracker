from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=500, verbose_name='نام محصول')
    torob_url = models.URLField(verbose_name='لینک ترب')
    image_url = models.URLField(blank=True, null=True, verbose_name='عکس محصول')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'محصول'
        verbose_name_plural = 'محصولات'


class Price(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='prices', verbose_name='محصول')
    shop_name = models.CharField(max_length=300, verbose_name='نام فروشگاه')
    price = models.PositiveBigIntegerField(verbose_name='قیمت')
    checked_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ بررسی')
    
    def __str__(self):
        return f"{self.product.name} - {self.shop_name} - {self.price}"
    
    class Meta:
        verbose_name = 'قیمت'
        verbose_name_plural = 'قیمت‌ها'
        ordering = ['price']  # ارزان‌ترین اول


class PriceAlert(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='alerts', verbose_name='محصول')
    target_price = models.PositiveBigIntegerField(verbose_name='قیمت هدف')
    email = models.EmailField(verbose_name='ایمیل')
    is_active = models.BooleanField(default=True, verbose_name='فعال')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"هشدار برای {self.product.name} - زیر {self.target_price}"
    
    class Meta:
        verbose_name = 'هشدار قیمت'
        verbose_name_plural = 'هشدارهای قیمت'