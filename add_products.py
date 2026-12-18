import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'TechKart.settings')
django.setup()

from store.models import Product
from store.models import Product

data = [
    ("iPhone 15 Pro", 129999, "A17 Pro Chip, 256GB, Titanium", "https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=500"),
    ("Samsung Galaxy S24 Ultra", 119999, "200MP Camera, 512GB, S-Pen", "https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=500"),
    ("OnePlus 12", 64999, "16GB RAM, 512GB, 100W Charging", "https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=500"),
    ("Google Pixel 8 Pro", 94999, "Best AI Camera, 256GB", "https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=500"),
    ("Nothing Phone 2", 44999, "Glyph Interface, 256GB", "https://images.unsplash.com/photo-1592286927505-1def25115558?w=500"),
    ("MacBook Air M2", 94990, "Apple M2 Chip, 8GB, 256GB", "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=500"),
    ("HP Pavilion 15 Laptop", 62990, "i5 12th Gen, 16GB, 512GB SSD", "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=500"),
    ("Dell XPS 13", 89990, "i7, 16GB, 512GB, Ultra Slim", "https://images.unsplash.com/photo-1593642702821-c8da6771f0c6?w=500"),
    ("Sony WH-1000XM5", 24990, "Noise Cancelling Headphones", "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500"),
    ("AirPods Pro 2", 18999, "Active Noise Cancellation, USB-C", "https://images.unsplash.com/photo-1606220945770-b5b6c2c55bf1?w=500"),
    ("Apple Watch Series 9", 39900, "GPS, Always-On Display", "https://images.unsplash.com/photo-1546868871-7041f2a55e12?w=500"),
    ("Samsung Galaxy Watch 6", 28999, "Super AMOLED, Health Tracking", "https://images.unsplash.com/photo-1579586337278-3befd40fd17a?w=500"),
    ("Canon EOS 1500D Camera", 47999, "24.1MP DSLR with Lens", "https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=500"),
    ("Sony PS5 Console", 54990, "825GB SSD, DualSense Controller", "https://images.unsplash.com/photo-1606813907291-d86efa9b94db?w=500"),
    ("JBL Flip 6 Speaker", 9999, "Portable Bluetooth Speaker", "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=500"),
    ("Logitech MX Master 3S Mouse", 7995, "Wireless, Silent Clicks", "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=500"),
    ("Boat Airdopes 141", 1299, "Wireless Earbuds, 42H Playback", "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=500"),
    ("iPad 10th Gen", 39900, "10.9 inch, WiFi, 64GB", "https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?w=500"),
    ("Realme 12 Pro+", 29999, "120Hz Curved Display, 200MP", "https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=500"),
    ("Asus ROG Gaming Laptop", 109990, "RTX 4060, Ryzen 9, 16GB", "https://images.unsplash.com/photo-1603302576837-37561b2e2302?w=500"),
]
for name, price, desc, img in data:
    Product.objects.get_or_create(name=name, defaults={'price': price, 'description': desc, 'image': img})
print("Done babu! 20 products added!")