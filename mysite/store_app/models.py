from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

StatusChoices = (
('pro', 'pro'),
('silver', 'silver'),
('bronze', 'bronze'),
('simple', 'simple'),
)


class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(default=0)
    phone_number = PhoneNumberField(region='KG', default='+996')
    profile_image = models.ImageField(upload_to='profile_images/')
    status = models.CharField(max_length=7, choices=StatusChoices, default='simple')


class Category(models.Model):
    category_name = models.CharField(max_length=32, unique=True)
    category_image = models.ImageField(upload_to='product_images/')

    def __str__(self):
        return self.category_name


class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='sub_categories')
    sub_category_name = models.CharField(max_length=32)

    def __str__(self):
        return f'{self.category}: {self.sub_category_name}'

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    sub_category = models.ForeignKey(SubCategory, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=32)
    product_image = models.ImageField(upload_to='product_images/')
    price = models.PositiveSmallIntegerField(default=0)
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return f'{self.sub_category} | {self.product_name}'

    def get_avg_rating(self):
        reviews = self.reviews.all()
        if reviews:
            return sum([i.stars for i in reviews]) / reviews.count()
        return 0

    def get_count_rating(self):
        reviews = self.reviews.all()
        if reviews:
            return reviews.count()
        return 0


class ImageProduct(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images_product')
    image = models.ImageField(upload_to='images_product/')


class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    comment = models.TextField(null=True, blank=True)
    stars = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)], null=True, blank=True)
    image = models.ImageField(upload_to='review_images/', null=True, blank=True)
    video = models.FileField(upload_to='review_videos/', null=True, blank=True)

    def __str__(self):
        return f'{self.user} | {self.product} | {self.stars}'

class Cart(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

    def get_all_sum(self):
        items = self.items.all()
        if items:
            all_sum = sum([i.get_product_all_sum() for i in items])
            discount = 0

            if self.user.status == 'pro':
                discount = 0.70
            elif self.user.status == 'silver':
                discount = 0.50
            elif self.user.status == 'bronze':
                discount = 0.20

            discount_sum = all_sum * (1 - discount)
            return round(discount_sum, 2)


        return 0

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField(default=1)

    def get_product_all_sum(self):
        return self.quantity * self.product.price


class Favorite(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)