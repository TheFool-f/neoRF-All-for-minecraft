from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth import authenticate, login
from django.core.mail import send_mail

def login_account(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            print("user:", user)
            return JsonResponse({"success": True, "redirect": "https://www.baidu.com"})
        else:
            return JsonResponse({"success": False, "error": "用户名或密码错误"}, status=401)
    return render(request, "login/login.html")
def send_verification_code(request):
    if request.method == "POST":
        email = request.POST.get("email")
        # 在这里添加发送验证码的逻辑，例如调用邮件服务发送验证码
        # 你可以使用 Django 的邮件功能或第三方邮件服务
        # 例如，使用 Django 的 send_mail 函数发送邮件
        # send_mail("验证码", "你的验证码是: 123456", "
def register_account(request):
    if request.method == "POST":
        email = request.POST.get("email")
        username = request.POST.get("username")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")
        # 在这里添加注册逻辑，例如创建用户
        if not username or not password1 or not password2:
            return JsonResponse({"success": False, "error": "用户名和密码不能为空"}, status=400)
        
        if password1 != password2:
            return JsonResponse({"success": False, "error": "两次输入的密码不一致"}, status=400)
        
        return JsonResponse({"success": True, "redirect": "https://www.baidu.com"})
    return render(request, "login/register.html")