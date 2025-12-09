from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager,PermissionsMixin
from django.contrib.auth.hashers import make_password,check_password

class UseManager(BaseUserManager):
    def create_user(self,email,password=None, **extra_fields):
        if not email:
            raise ValueError("Email is required")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save()
        return user
    def create_superuser(self,email,password=None, **extra_fields):
        extra_fields.setdefault('is_staff',True)
        extra_fields.setdefault('is_superuser',True)
        return self.create_user(email,password=password,**extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=50, unique=True)
    phone_no = models.CharField(max_length=10, blank=True, null=True)
    age = models.IntegerField(blank=True, null=True)
    modified_at = models.DateTimeField(auto_now_add=True)
    modified_by = models.CharField(max_length=200)
    token = models.CharField(max_length=256, blank=True, null=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)

    objects = UseManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name']
    
    
#     def __str__(self):
#         return self.email
    


# class CustomUser(models.Model):
#     id = models.AutoField(primary_key=True)
#     name = models.CharField(max_length=50)
#     email = models.EmailField(unique=True, max_length=50)
#     phone_no = models.CharField(max_length=10, blank=True, null=True)
#     age = models.IntegerField(blank=True, null=True)
#     password = models.CharField(max_length=256)  
#     modified_at = models.DateTimeField(auto_now_add=True)
#     modified_by = models.CharField(max_length=200)

#     def hash_password(self, password):
#         self.password = make_password(password) 
#         self.save(update_fields=['password'])

#     def custom_check_password(self, password):
#         return check_password(password, self.password)

#     def __str__(self):
#         return self.email



class Category(models.Model):
    id = models.IntegerField(primary_key=True)
    category = models.CharField(max_length=50,unique=True)
    description = models.TextField(max_length=800,blank=True)


    icon = models.ImageField(upload_to='photo/',blank=True,null=True)
    color = models.CharField(max_length=20,blank=True,null=True)


    created_by = models.ForeignKey(User,on_delete=models.DO_NOTHING,related_name="created_by_category")
    modified_at = models.DateTimeField(auto_now_add=True)
    modified_by= models.ForeignKey(User,on_delete=models.DO_NOTHING,related_name="modified_by_user_category")

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.category

class Hashtags(models.Model):
    name = models.CharField(max_length=50,unique=True)
    

class Blog(models.Model):
    title = models.CharField(max_length=200,blank=True)

    content = models.TextField(blank=True)
    author = models.ForeignKey(User,on_delete=models.DO_NOTHING,related_name="modified_by_Blog")
     
    thumbnail = models.ImageField(upload_to='photo/',blank=True,null=True)
    views = models.PositiveBigIntegerField(default=0)
    hashtags = models.ManyToManyField(Hashtags,blank=True,related_name="blog_hashtags")#models.CharField(max_length=200,blank=True)
    featured = models.BooleanField(default=False)
    status = models.BooleanField(default=False)
    reading_time = models.PositiveBigIntegerField(default=1)

    category = models.ForeignKey(Category,on_delete=models.DO_NOTHING,related_name="category_of_blog")
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now_add=True)
    modified_by= models.ForeignKey(User,on_delete=models.DO_NOTHING,related_name="modified_by_user_blog")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title


class Comment(models.Model):
    id = models.IntegerField(primary_key=True)
    blog = models.ForeignKey(Blog, on_delete=models.DO_NOTHING, related_name='comments')
    images = models.ImageField(upload_to='photo/',blank=True,null=True)
    body = models.TextField(blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.TimeField(auto_now_add=True)
    created_by = models.ForeignKey(User,on_delete=models.DO_NOTHING,related_name='created_by_comment')
    modified_by = models.ForeignKey(User,on_delete=models.DO_NOTHING,related_name='modified_by_user_comment')

    def __str__(self):
        return f"{self.blog} -- {self.body}"


# Create your models here.

# Create your models here.


# Create your models here.


# Create your models here.


# Create your models here.
