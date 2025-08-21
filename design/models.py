from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User


# Create your models here.


class Category(models.Model):
    title = models.CharField(max_length=255, verbose_name='Category name')

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('category', kwargs={'pk': self.pk})

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'


class Cinema(models.Model):
    title = models.CharField(max_length=255, verbose_name='Design name')
    context = models.TextField(verbose_name='Design description')
    photo = models.ImageField(upload_to='photos/', null=True, blank=True)  # Not mandatory field to fill in
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Date of creation')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Date of change')
    price = models.FloatField(default=500, verbose_name='Price')
    views = models.IntegerField(default=0, verbose_name='Views')
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    video = models.CharField(max_length=255, verbose_name='Video link', null=True, blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, verbose_name='Author')

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('cinema', kwargs={'pk': self.pk})

    def get_photo_cinema(self):
        try:
            return self.photo.url
        except:
            return 'https://sun9-74.userapi.com/impg/AOL7ECuxgUxF9NR6TRgz6sf1RLfJMLUsYtlLiA/iSK0sCik8tw.jpg?size=604x340&quality=96&sign=c865f67d4ea5b96b693eb495d673f3d9&type=album'

    class Meta:
        verbose_name = 'Design'
        verbose_name_plural = 'Designs'


class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Commentator')
    cinema = models.ForeignKey(Cinema, on_delete=models.CASCADE, verbose_name='Cinema')
    text = models.TextField(verbose_name='Comment')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Comment date')

    def __str__(self):
        return self.user.username

    class Meta:
        verbose_name = 'Comment'
        verbose_name_plural = 'Comments'


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name='User')
    photo = models.ImageField(upload_to='profiles/', blank=True, null=True, verbose_name='Profile photo')
    phone_number = models.CharField(max_length=30, blank=True, null=True, verbose_name='Phone number')
    about_user = models.CharField(max_length=100, blank=True, null=True, verbose_name='About user')
    publisher = models.BooleanField(default=True, verbose_name='Agreement to add video')

    def __str__(self):
        return self.user.username

    # Method of model for getting user's photo
    def get_photo_user(self):
        try:
            return self.photo.url
        except:
            return 'https://bootdey.com/img/Content/avatar/avatar7.png'

    class Meta:
        verbose_name = 'Profile'
        verbose_name_plural = 'Profiles'


class FavoriteCinema(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Customer')
    cinema = models.ForeignKey(Cinema, on_delete=models.CASCADE, verbose_name='Design')

    def __str__(self):
        return self.cinema.title

    class Meta:
        verbose_name = 'Favorite'
        verbose_name_plural = 'Favorites'


class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Customer')
    first_name = models.CharField(max_length=250, default='', verbose_name='Customer name')
    last_name = models.CharField(max_length=250, default='', verbose_name='Customer name')

    def __str__(self):
        return self.first_name

    class Meta:
        verbose_name = 'Customer'
        verbose_name_plural = 'Customers'


class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Customer')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Order date')
    is_completed = models.BooleanField(default=False, verbose_name='Complete order')
    shipping = models.BooleanField(default=True, verbose_name='Shipping')

    def __str__(self):
        return str(self.pk)

    class Meta:
        verbose_name = 'Order'
        verbose_name_plural = 'Orders'

    @property
    def get_cart_total_price(self):
        order_cinemas = self.ordercinema_set.all()  # Here we getting the ordered cinema that was ordered
        total_price = sum([cinema.get_total_price for cinema in order_cinemas])
        return total_price

    @property
    def get_cart_total_quantity(self):
        order_cinemas = self.ordercinema_set.all()  # Here we getting the ordered cinema that was ordered
        total_quantity = sum([cinema.quantity for cinema in order_cinemas])
        return total_quantity


class OrderCinema(models.Model):
    cinema = models.ForeignKey(Cinema, on_delete=models.SET_NULL, null=True, verbose_name='Cinema')
    order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True, verbose_name='Order')
    quantity = models.IntegerField(default=0, null=True, blank=True, verbose_name='Quantity')
    added_at = models.DateTimeField(auto_now_add=True, verbose_name='Added date')

    class Meta:
        verbose_name = 'Order'
        verbose_name_plural = 'Orders'

    #  This method will count price and quantity of the cinema or product
    @property  # Decorator we use to call another models
    def get_total_price(self):
        total_price = self.cinema.price * self.quantity
        return total_price


# Model for delivery address
class ShippingAddress(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, verbose_name='Customer')
    order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True, verbose_name='Order')
    address = models.CharField(max_length=300, verbose_name='Address (St, house)')
    city = models.ForeignKey('City', on_delete=models.CASCADE, verbose_name='City')
    region = models.CharField(max_length=300, verbose_name='Region')
    phone = models.CharField(max_length=250, verbose_name='Phone number')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Delivery date')

    def __str__(self):
        return self.address

    class Meta:
        verbose_name = 'Delivey address'
        verbose_name_plural = 'Delivey addresses'


class City(models.Model):
    city = models.CharField(max_length=300, verbose_name='City')

    def __str__(self):
        return self.city

    class Meta:
        verbose_name = 'City'
        verbose_name_plural = 'Cities'
