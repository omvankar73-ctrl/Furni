from django.shortcuts import render, redirect
from .models import *
import random
from django.core.mail import send_mail
from django.conf import settings
import razorpay

# Create your views here.
def index(request):
    return render(request, 'index.html')
def about(request):
    return render(request, 'about.html')
def blog(request):
    return render(request, 'blog.html')
def cart(request):
    return render(request, 'cart.html')
def checkout(request):
    return render(request, 'checkout.html')
def services(request):
    return render(request, 'services.html')
def shop(request):
    return render(request, 'shop.html')
def thankyou(request):
    return render(request, 'thankyou.html')
def signup(request):
    if request.method=='POST':
        try:
            User.objects.get(email=request.POST['email'])
            msg="Email already exists"
            return render(request,'signup.html',{'msg':msg})
        except:
            if request.POST['password']==request.POST['cpassword']:
                User.objects.create(
                    name=request.POST['name'],
                    email=request.POST['email'],
                    mobile=request.POST['mobile'],
                    password=request.POST['password'],
                    profile=request.FILES['profile'],
                    usertype=request.POST['usertype']
                )
                msg="signup successful"
                return render(request,'signup.html',{'msg':msg})
            else:
                msg="password and confirm password does not match"
                return render(request,'signup.html',{'msg':msg})
    else:
        return render(request,'signup.html')
def login(request):
    if request.method=='POST':
        try:
            user=User.objects.get(email=request.POST['email'],password=request.POST['password'])
            request.session['email']=user.email
            request.session['profile']=user.profile.url
            if user.usertype=='customer':
                return redirect('index')
            else:
                return redirect('sindex')
        except:
            msg="invalid email or password"
            return render(request,'login.html',{'msg':msg})
    else:
        return render(request,'login.html')
def logout(request):
    del request.session['email']
    del request.session['profile']
    return redirect('login')

def fpass(request):
    if request.method=='POST':
        try:
            user=User.objects.get(email=request.POST['email'])
            otp=random.randint(1000,9999)
            subject='Your OTP for password reset'
            message='hi'+user.name+',your otp is '+str(otp)
            email_from=settings.EMAIL_HOST_USER
            recipient_list=[user.email,]
            send_mail(subject,message,email_from,recipient_list)
            request.session['email']=user.email
            request.session['otp']=otp
            return render(request,'otp.html')
        except:
            msg="invalid email"
            return render(request,'fpass.html',{'msg':msg})
    else:
        return render(request,'fpass.html')

def otp(request):
    try:
        uotp=int(request.POST['otp'])
        otp=int(request.session['otp'])

        if uotp==otp:
            del request.session['otp']
            return redirect('newpass')
        else:
            msg="invalid otp"
            return render(request,'otp.html',{'msg':msg})
    except:
        return render(request,'otp.html')

def newpass(request):
    if request.method=='POST':
        try:
            user=User.objects.get(email=request.session['email'])

            if request.POST['password']==request.POST['cpassword']:
                user.password=request.POST['password']
                user.save()
                del request.session['email']
            else:
                msg="password and confirm password does not match"
                return render(request,'newpass.html',{'msg':msg})
        except:
            pass
    return render(request,'newpass.html')
def uprofile(request):
    user=User.objects.get(email=request.session['email'])
    if request.method=='POST':
        user.name=request.POST['name']
        user.mobile=request.POST['mobile']
        try:
            user.profile=request.FILES['profile']
            user.save()
            request.session['profile']=user.profile.url
        except:
            pass
        user.save()
        if user.usertype=='customer':
            return redirect('index')
        else:
            return redirect('sindex')
    if user.usertype=='customer':
        return render(request,'uprofile.html',{'user':user})
    else:
        return render(request,'suprofile.html',{'user':user})

def uppass(request):
    user=User.objects.get(email=request.session['email'])
    if request.method=='POST':
        if user.password==request.POST['opassword']:
            if request.POST['password']==request.POST['cpassword']:
                user.password=request.POST['password']
                user.save()
                return redirect('index')
            else:
                msg="password and confirm password does not match"
                return render(request,'uppass.html',{'msg':msg})
        else:
            msg="invalid old password"
            return render(request,'uppass.html',{'msg':msg})
    return render(request,'uppass.html')

def sindex(request):
    return render(request,'sindex.html')

def add(request):
    if request.method=='POST':
        try:
            user=User.objects.get(email=request.session['email'])
            Product.objects.create(
                user=user,
                pcategory=request.POST['pcategory'],
                pname=request.POST['pname'],
                pprice=request.POST['pprice'],
                pdesc=request.POST['pdesc'],
                pimage=request.FILES['pimage']
            )
            msg="Product added successfully"
            return render(request,'add.html',{'msg':msg})
        except:
            pass
    else:
      return render(request,'add.html')
def view(request):
    user=User.objects.get(email=request.session['email'])
    products=Product.objects.filter(user=user)
    return render(request,'view.html',{'products':products})

def delete(request, pk):
    user=User.objects.get(email=request.session['email'])
    products=Product.objects.filter(pk=pk)
    products.delete()
    return redirect('sindex')

def edit(request, pk):
    user=User.objects.get(email=request.session['email'])
    product=Product.objects.get(pk=pk)
    if request.method=='POST':
        product.pcategory=request.POST['pcategory']
        product.pname=request.POST['pname']
        product.pprice=request.POST['pprice']
        product.pdesc=request.POST['pdesc']
        try:
            product.pimage=request.FILES['pimage']
            product.save()
        except:
            pass
        product.save()
        return redirect('sindex')
    return render(request,'edit.html',{'product':product})

def shop(request):
    products=Product.objects.all()
    return render(request,'shop.html',{'products':products})

def addwhis(request,pk):
    user=User.objects.get(email=request.session['email'])
    product=Product.objects.get(pk=pk)
    Wishlist.objects.create(
        user=user,
        product=product
    )
    return redirect('wishlist')

def wishlist(request):
    user=User.objects.get(email=request.session['email'])
    w=Wishlist.objects.filter(user=user)
    request.session['wishlist']=len(w)
    return render(request,'wishlist.html',{'wishlists':w})

def deletewhis(request,pk):
    user=User.objects.get(email=request.session['email'])
    product=Product.objects.get(pk=pk)
    w=Wishlist.objects.get(user=user,product=product)
    w.delete()
    return redirect('wishlist')

def addcart(request,pk):
    user=User.objects.get(email=request.session['email'])
    product=Product.objects.get(pk=pk)
    Cart.objects.create(
        user=user,
        product=product,
        quantity=1,
        price=product.pprice,
        payment=False
    )
    return redirect('cart')

def cart(request):
    user = User.objects.get(email=request.session['email'])
    carts = Cart.objects.filter(user=user, payment=False)
    total = 0
    for i in carts:
        total += i.product.pprice * i.quantity

    client=razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
    payment = client.order.create({'amount': total * 100, 'currency': 'INR', 'payment_capture': '1'})
    context = {
        'carts': carts,
        'payment': payment,
        'total': total
    }
    return render(request, 'cart.html',  context)
def deletecart(request,pk):
    user=User.objects.get(email=request.session['email'])
    cart=Cart.objects.get(pk=pk)
    cart.delete()
    return redirect('cart')


def updatecart(request, pid):
    if request.method == "POST":
        cart = Cart.objects.get(id=pid)
        if request.POST['action'] == 'increase':
            cart.quantity += 1
        elif request.POST['action'] == 'decrease':
            if cart.quantity > 1:
                cart.quantity -= 1
        cart.save()
    return redirect('cart')


def removecart(request, pid):

    cart = Cart.objects.get(id=pid)

    cart.delete()

    return redirect('cart')

def success(request):
    user = User.objects.get(email=request.session['email'])
    carts = Cart.objects.filter(user=user)
    for cart in carts:
        cart.payment = True
        cart.save()
    return render(request, 'success.html',{'cart':cart})

def myorder(request):
    user=User.objects.get(email=request.session['email'])
    carts=Cart.objects.filter(user=user,payment=True)
    return render(request,'myorder.html',{'carts':carts})