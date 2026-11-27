from django.db import models
from django.contrib.auth.models import User



class UserProfile(models.Model):
    # 与自带 User 绑定，一个用户对应一个资料
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    
    #avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)#头像
    gender = models.CharField(max_length=10, choices=[('M', '男'), ('F', '女'), ('O', '其他')], blank=True)
    bio = models.TextField(max_length=500, blank=True,default='')#个人简介
    email = models.EmailField(max_length=254, blank=True,default='')#邮箱
    telephone = models.CharField(max_length=20, blank=True,default='')#电话
    age = models.PositiveIntegerField(null=True, blank=True,default=67)#年龄
    
    def __str__(self):
        return f"{self.user.username} 的资料"