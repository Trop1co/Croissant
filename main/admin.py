from django.contrib import admin
from .models import Product, ShoppingCart, Order, Promotion, Recipe, Delivery, User, Admin, Employee, Customer, Notification, CulinaryContent, OtherRecipe


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('ProductID', 'name', 'price', 'category', 'description')
    search_fields = ('name', 'category')

@admin.register(ShoppingCart)
class ShoppingCartAdmin(admin.ModelAdmin):
    list_display = ('CartID', 'totalAmount')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('OrderID', 'orderDate', 'status', 'deliveryAddress')
    list_filter = ('status',)
    search_fields = ('OrderID', 'status')

@admin.register(Promotion)
class PromotionAdmin(admin.ModelAdmin):
    list_display = ('PromoID', 'discount')
    search_fields = ('PromoID',)

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ('RecipeID', 'instructions')

@admin.register(OtherRecipe)
class OtherRecipeAdmin(admin.ModelAdmin):
    list_display = ('nameproducts', 'instructions')

@admin.register(Delivery)
class DeliveryAdmin(admin.ModelAdmin):
    list_display = ('DeliveryID', 'orderID', 'courierID', 'status')

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('UserID', 'login', 'email', 'role', 'phoneNumber', 'address', 'datebirth')
    search_fields = ('login', 'email')

@admin.register(Admin)
class AdminAdmin(admin.ModelAdmin):
    list_display = ('AdminID', 'name', 'email', 'role')

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('EmployeeID', 'name', 'role')

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('CustomerID', 'firstName', 'lastName', 'registrationDate')

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('NotificationID', 'message', 'recipientID')

@admin.register(CulinaryContent)
class CulinaryContentAdmin(admin.ModelAdmin):
    list_display = ('ContentID', 'title', 'text')
