import random
import time
from django.shortcuts import render, redirect
from django.core.mail import send_mail

def home(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')

        otp = str(random.randint(100000, 999999))

        request.session['name'] = name
        request.session['email'] = email
        request.session['otp'] = otp
        request.session['otp_time'] = time.time()

        send_mail('Your OTP Code', f'Hello {name}, your OTP is {otp}.',
          None, [email])
        
        return redirect('verify')
    return render(request, 'home.html')

def verify(request):
    error = None
    if request.method == 'POST':
        entered = request.POST.get('otp')
        saved = request.session.get('otp')
        sent_at = request.session.get('otp_time', 0)

        if time.time() - sent_at > 300:
            error = 'OTP expired. Please start again.'
        elif entered == saved:
            request.session.pop('otp', None)
            return redirect('success')
        else:
            error = 'Wrong OTP. Try again.'
    return render(request, 'verify.html', {'error': error})

def success(request):
    name = request.session.get('name', 'User')
    return render(request, 'success.html', {'name': name})
