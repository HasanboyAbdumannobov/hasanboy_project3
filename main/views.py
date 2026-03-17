from django.shortcuts import render, get_object_or_404, redirect
from .models import Category, Product, ProductImage
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .models import Profile

def index(request):
    categories = Category.objects.all()
    products = Product.objects.all()
    context = {
        'categories': categories,
        'products': products
    }
    return render(request, 'index.html', context)

def product_by_cotegory(request, slug):
    categories = Category.objects.all()
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category)
    context = {
        'categories':categories,
        'category':category,
        'products':products,
    }
    return render(request, 'index.html', context)


def product_detail(request, id):
    product= get_object_or_404(Product, id=id)
    context = {
        'product':product
    }
    return render(request, 'single.html', context)


def register_view(request):
    form = UserCreationForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user)
            login(request, user)
            return redirect('profile')
        context = {
            'form':form
        }

    return render(request, 'register.html', context)


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('profile')
        else:
            error = 'username yoko parol hato'
        context = {
            'error':error
        }

    return render(request, 'login.html', context)


@login_required
def profile_view(request):
    profile = Profile.objects.get_or_create(user=request.user)
    created = Profile.objects.get_or_create(user=request.user)
    context = {
        'profile':profile
    }
    return render(request, 'profile.html', context)


@login_required
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')
    return render(request, 'logout.html')