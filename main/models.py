from django.db import models
from django.contrib.auth.models import User
from django.conf import settings
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager

class Product(models.Model):
    ProductID = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    price = models.FloatField()
    description = models.TextField()
    category = models.CharField(max_length=255)
    image = models.ImageField(upload_to='static/images/')

    def __str__(self):
        return self.name

class ShoppingCart(models.Model):
    CartID = models.AutoField(primary_key=True)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='cart',
        null=True,
        blank=True
    )
    items = models.ManyToManyField(Product, related_name='carts')
    totalAmount = models.FloatField(default=0.0)


class CartItem(models.Model):
    cart = models.ForeignKey(ShoppingCart, on_delete=models.CASCADE, related_name='cart_items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    # Уникальность пары cart и product
    class Meta:
        unique_together = ('cart', 'product')

    @property
    def total_price(self):
        return self.product.price * self.quantity


class Order(models.Model):
    OrderID = models.AutoField(primary_key=True)
    orderDate = models.DateField(auto_now_add=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    products = models.ManyToManyField(Product)
    deliveryAddress = models.CharField(max_length=255)
    status = models.CharField(max_length=50, default='В обработке')

class Promotion(models.Model):
    PromoID = models.AutoField(primary_key=True)
    products = models.ManyToManyField(Product)
    discount = models.FloatField()

class Recipe(models.Model):
    RecipeID = models.AutoField(primary_key=True)
    products = models.ManyToManyField(Product)
    ingridients = models.TextField()
    instructions = models.TextField()

class OtherRecipe(models.Model):
    OtherRecipeID = models.AutoField(primary_key=True)
    nameproducts = models.TextField()
    ingridients = models.TextField()
    instructions = models.TextField()

class Delivery(models.Model):
    DeliveryID = models.AutoField(primary_key=True)
    orderID = models.ForeignKey(Order, on_delete=models.CASCADE)
    courierID = models.IntegerField()
    status = models.CharField(max_length=50)

class Account(models.Model):
    UserID = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
    nickName = models.CharField(max_length=255)
    status = models.CharField(max_length=50)
    role = models.CharField(max_length=50)
    email = models.EmailField()
    phoneNumber = models.CharField(max_length=15, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    datebirth = models.DateField(blank=True, null=True)

    class Meta:
        abstract = True  # Делает класс абстрактным

class UserManager(BaseUserManager):
    def create_user(self, login, email, password=None, **extra_fields):
        if not login:
            raise ValueError("The Login field must be set")
        email = self.normalize_email(email)
        user = self.model(login=login, email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, login, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(login, email, password, **extra_fields)

class User(AbstractBaseUser, PermissionsMixin):
    UserID = models.AutoField(primary_key=True)
    login = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)
    role = models.CharField(max_length=50)

    phoneNumber = models.CharField(max_length=15, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    datebirth = models.DateField(blank=True, null=True)

    objects = UserManager()

    USERNAME_FIELD = "login"
    REQUIRED_FIELDS = ["email"]

    def __str__(self):
        return self.login

class Admin(models.Model):
    AdminID = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    password = models.CharField(max_length=255)
    email = models.EmailField()
    role = models.CharField(max_length=50)

    def has_perm(self, perm, obj=None):
        return True  # Реализуйте логику прав доступа, если нужно

    def has_module_perms(self, app_label):
        return True  # Разрешаем доступ ко всем приложениям

    @property
    def is_staff(self):
        return self.role == "admin"

class Employee(models.Model):
    EmployeeID = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    role = models.CharField(max_length=50)

class Customer(models.Model):
    CustomerID = models.AutoField(primary_key=True)
    firstName = models.CharField(max_length=255)
    lastName = models.CharField(max_length=255)
    registrationDate = models.DateTimeField(auto_now_add=True)

class Notification(models.Model):
    NotificationID = models.AutoField(primary_key=True)
    message = models.TextField()
    recipientID = models.IntegerField()

class CulinaryContent(models.Model):
    ContentID = models.AutoField(primary_key=True)
    title = models.CharField(max_length=255)
    text = models.TextField()
    otherInformation = models.TextField(blank=True)
