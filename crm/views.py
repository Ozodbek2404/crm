from django.shortcuts import render, get_object_or_404, redirect
from .models import Customer
from .forms import CustomerForm


def customer_list(request):
    customers = Customer.objects.all()
    return render(request, "customer/list.html", {"customers": customers})


def customer_detail(request, slug):
    customer = get_object_or_404(Customer, slug=slug)
    return render(request, "customer/detail.html", {"customer": customer})


def customer_create(request):
    if request.method == "POST":
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("customer_list")
    else:
        form = CustomerForm()
    return render(request, "customer/form.html", {"form": form})


def customer_update(request, slug):
    customer = get_object_or_404(Customer, slug=slug)
    if request.method == "POST":
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            return redirect("customer_detail", slug=customer.slug)
    else:
        form = CustomerForm(instance=customer)
    return render(request, "customer/form.html", {"form": form})


def customer_delete(request, slug):
    customer = get_object_or_404(Customer, slug=slug)
    if request.method == "POST":
        customer.delete()
        return redirect("customer_list")
    return render(request, "customer/delete.html", {"customer": customer})
