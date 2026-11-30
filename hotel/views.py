from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Contact, Product, Room

def home_view(request):
    rooms = Room.objects.filter(is_available=True).order_by('id')
    return render(request, 'home.html', {'rooms': rooms})

def about_view(request):
    products = Product.objects.filter(is_available=True).order_by('-id')[:6]
    return render(request, 'about.html', {'products': products})

def product_list_view(request):
    products = Product.objects.all().order_by('-id')
    query = request.GET.get('q', '').strip()
    if query:
        products = products.filter(name__icontains=query)
    available_count = products.filter(is_available=True).count()
    return render(request, 'product_list.html', {
        'products': products,
        'query': query,
        'total_count': products.count(),
        'available_count': available_count,
    })

def product_detail_view(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    related_products = Product.objects.exclude(id=product.id).order_by('-id')[:3]
    return render(request, 'product_detail.html', {
        'product': product,
        'related_products': related_products,
    })

def contact_view(request):
    error = None
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('tel', '').strip()
        message = request.POST.get('message', '').strip()

        if not name or not email or not message:
            error = 'لطفاً تمامی فیلدهای ستاره‌دار را تکمیل نمایید.'
        else:
            Contact.objects.create(
                name=name,
                email=email,
                phone=phone,
                message=message
            )
            messages.success(request, 'پیام شما با موفقیت ارسال شد و به زودی با شما تماس خواهیم گرفت.')
            return redirect('contact')

    return render(request, 'contact.html', {'error': error})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    error = None
    username_input = ''

    if request.method == 'POST':
        username_input = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        if not username_input or not password:
            error = 'لطفاً نام کاربری و رمز عبور را وارد کنید.'
        else:
            target_username = username_input
            if '@' in username_input:
                user_by_email = User.objects.filter(email__iexact=username_input).first()
                if user_by_email:
                    target_username = user_by_email.username

            user = authenticate(request, username=target_username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'خوش آمدید، {user.get_full_name() or user.username} عزیز.')
                next_url = request.POST.get('next') or request.GET.get('next')
                if next_url:
                    return redirect(next_url)
                return redirect('home')
            else:
                error = 'نام کاربری یا رمز عبور اشتباه است.'

    return render(request, 'login.html', {
        'error': error,
        'username': username_input
    })

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    error = None
    full_name = ''
    username = ''
    email = ''

    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not full_name or not username or not email or not password:
            error = 'تمامی فیلدها الزامی هستند.'
        elif password != confirm_password:
            error = 'رمز عبور و تکرار آن یکسان نیستند.'
        elif len(password) < 6:
            error = 'رمز عبور باید حداقل ۶ کاراکتر باشد.'
        elif User.objects.filter(username__iexact=username).exists():
            error = 'این نام کاربری قبلاً ثبت شده است.'
        elif User.objects.filter(email__iexact=email).exists():
            error = 'این آدرس ایمیل قبلاً ثبت شده است.'
        else:
            name_parts = full_name.split(' ', 1)
            first_name = name_parts[0]
            last_name = name_parts[1] if len(name_parts) > 1 else ''

            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name
            )
            login(request, user)
            messages.success(request, f'ثبت‌نام شما با موفقیت انجام شد. خوش آمدید، {full_name} عزیز.')
            return redirect('home')

    return render(request, 'register.html', {
        'error': error,
        'full_name': full_name,
        'username': username,
        'email': email
    })

def logout_view(request):
    logout(request)
    messages.success(request, 'شما با موفقیت از حساب کاربری خود خارج شدید.')
    return redirect('home')
