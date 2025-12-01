from django.db import models
from django.utils.text import slugify
from django.urls import reverse


class Customer(models.Model):
    customer_id = models.CharField(max_length=10, unique=True)
    company_name = models.CharField(max_length=200)
    contact_name = models.CharField(max_length=100)
    address = models.CharField(max_length=250)
    city = models.CharField(max_length=50)
    country = models.CharField(max_length=50)
    phone = models.CharField(max_length=50)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.company_name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("customer_detail", kwargs={"slug": self.slug})

    def str(self):
        return self.company_name


class Employee(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    title = models.CharField(max_length=100)
    birth_date = models.DateField()
    hire_date = models.DateField()
    city = models.CharField(max_length=50)
    country = models.CharField(max_length=50)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.first_name + " " + self.last_name)
        super().save(*args, **kwargs)

    def str(self):
        return f"{self.first_name} {self.last_name}"


class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    order_date = models.DateField()
    required_date = models.DateField()
    shipped_date = models.DateField(null=True, blank=True)
    freight = models.DecimalField(max_digits=10, decimal_places=2)
    ship_name = models.CharField(max_length=200)
    ship_city = models.CharField(max_length=100)
    ship_country = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.customer.company_name}-{self.order_date}")
        super().save(*args, **kwargs)

    def str(self):
        return f"Order #{self.id}"
