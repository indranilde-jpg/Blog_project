from rest_framework import serializers
from .models import User,Category,Blog,Comment,Hashtags

from django.contrib.auth.hashers import make_password,check_password

from rest_framework.authentication import BaseAuthentication
from rest_framework import exceptions
import base64

            
        
    

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'
        extra_kwargs = {'password': {'write_only': True}}  

    def create(self, validated_data):
        password = validated_data.pop('password')        
        user = User(**validated_data)             
        user.set_password(password)
        user.save()                    
        return user                                     

    
    # def update(self, instance, validated_data):
    #     if 'password' in validated_data:
    #         password = validated_data.pop('password')
    #         instance.set_password(password)
    #     return super().update(instance, validated_data)
    

    
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class HashtagsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hashtags
        fields = '__all__'

class BlogSerializer(serializers.ModelSerializer):
    hashtags = serializers.ListField(
        child=serializers.CharField(), write_only=True
    )

    hashtag_list = serializers.SlugRelatedField(
        many=True,
        read_only=True,
        slug_field='name',
        source='hashtags'
    )

    class Meta:
        model = Blog
        fields = [
            'id', 'title', 'content', 'author', 'thumbnail',
            'views', 'hashtags', 'hashtag_list', 'featured', 'status',
            'reading_time', 'category', 'created_at', 'modified_at',
            'modified_by', 'is_active'
        ]
        read_only_fields = ['created_at', 'modified_at', 'modified_by']


    def create(self, validated_data):
        hashtag_data = validated_data.pop('hashtags', [])
        request = self.context.get('request')
        print(request.user.id)
        blog = Blog.objects.create(
            modified_by=request.user,
            **validated_data
        )

        self._handle_hashtags(blog, hashtag_data)
        return blog


    def _handle_hashtags(self, blog, hashtag_data):
        for tag in hashtag_data:
            hashtag, created = Hashtags.objects.get_or_create(name=tag)
            blog.hashtags.add(hashtag)





    def custom_hashtag(self, blog, hashtag_data):
        for tag in hashtag_data:
            hashtag, created = Hashtags.objects.get_or_create(name=tag)
            blog.hashtags.add(hashtag)







class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields= '__all__'
        
