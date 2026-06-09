from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'categories'

    def __str__(self):
        return self.name


class Measure(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'measures'


class ProductName(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'product_names'

    def __str__(self):
        return self.name


class Producer(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'producers'

    def __str__(self):
        return self.name


class Provider(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'providers'


class Product(models.Model):
    article = models.CharField(max_length=255)
    name = models.ForeignKey(ProductName, on_delete=models.DO_NOTHING, db_column='name_id')
    measure = models.ForeignKey(Measure, on_delete=models.DO_NOTHING, db_column='measure_id')
    price = models.IntegerField()
    provider = models.ForeignKey(Provider, on_delete=models.DO_NOTHING, db_column='provider_id')
    producer = models.ForeignKey(Producer, on_delete=models.DO_NOTHING, db_column='producer_id')
    category = models.ForeignKey(Category, on_delete=models.DO_NOTHING, db_column='category_id')
    sale = models.IntegerField()
    count = models.IntegerField()
    description = models.TextField(blank=True, null=True)
    photo = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'products'

    def __str__(self):
        return f"{self.name or ''} - {self.price}"


class Role(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'roles'

    def __str__(self):
        return self.name


class User(models.Model):
    role = models.ForeignKey(Role, on_delete=models.DO_NOTHING, db_column='role_id')
    name = models.CharField(max_length=255)
    login = models.CharField(max_length=255)
    password = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'users'

    def __str__(self):
        return self.name


class Status(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'statuses'

    def __str__(self):
        return self.name


class PickupPoint(models.Model):
    index = models.CharField(max_length=255)
    city = models.CharField(max_length=255)
    street = models.CharField(max_length=255)
    building = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'pickup_points'

    def __str__(self):
        return f"{self.city}, {self.street} {self.building or ''}"


class Order(models.Model):
    order_id = models.IntegerField()
    product = models.ForeignKey(Product, on_delete=models.DO_NOTHING, db_column='product_id')
    droduct_count = models.IntegerField(db_column='droduct_count')
    order_date = models.DateField(db_column='order-date')
    delivery_date = models.DateField()
    pickup_point = models.ForeignKey(PickupPoint, on_delete=models.DO_NOTHING, db_column='pickup_point_id')
    user = models.ForeignKey(User, on_delete=models.DO_NOTHING, db_column='user_id')
    delivery_code = models.IntegerField()
    status = models.ForeignKey(Status, on_delete=models.DO_NOTHING, db_column='status_id')

    class Meta:
        managed = False
        db_table = 'orders'

    def __str__(self):
        return f"Order #{self.order_id}"
