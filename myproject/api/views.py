from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view, authentication_classes, permission_classes, parser_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.pagination import LimitOffsetPagination
from django.contrib.auth import authenticate
from rest_framework.exceptions import NotAuthenticated, AuthenticationFailed
from rest_framework_simplejwt.exceptions import InvalidToken, TokenError

from rest_framework.views import exception_handler
from .models import User, Category, Blog, Comment
from .serializers import UserSerializer, CategorySerializer, BlogSerializer, CommentSerializer
from .token_required import token_required
from rest_framework.parsers import MultiPartParser, FormParser


# ---------------- LOGIN (Public) ----------------
@api_view(['POST'])
def login_create(request):
    email = request.data.get('email')
    password = request.data.get('password')

    user = authenticate(request, username=email, password=password)

    if user:
        refresh = RefreshToken.for_user(user)
        token = refresh
        user.token = token
        user.save(update_fields=["token"])
        return Response({
            "message": "Login successful",
            "token": {
                "access": str(refresh.access_token),
                "refresh": str(refresh)
            },
            "user_data": UserSerializer(user).data
        }, status=status.HTTP_200_OK)

    return Response({"message": "Invalid email or password"}, status=status.HTTP_401_UNAUTHORIZED)


# def custom_exception_handler(exc, context):
#     response = exception_handler(exc, context)

#     if isinstance(exc, NotAuthenticated):
#         return Response({"message": "Token required"}, status=401)

#     if isinstance(exc, AuthenticationFailed):
#         return Response({"message": "Invalid token"}, status=401)

#     if isinstance(exc, (InvalidToken, TokenError)):
#         return Response({"message": "Token expired"}, status=401)

#     return response


# ---------------- USER CRUD ----------------
@api_view(['GET'])
@token_required
def user_list(request):
    users = User.objects.all()
    paginator = LimitOffsetPagination()
    result = paginator.paginate_queryset(users, request)
    serializer = UserSerializer(result, many=True)
    return paginator.get_paginated_response(serializer.data)


@api_view(['POST'])
def user_create(request):
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User created", "data": serializer.data},
                        status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PATCH', 'DELETE'])
@token_required
def user_details(request, pk):
    user = get_object_or_404(User, id=pk)

    if request.method == 'GET':
        return Response(UserSerializer(user).data)

    if request.method == 'PATCH':
        serializer = UserSerializer(user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    user.delete()
    return Response({"message": "User deleted"}, status=status.HTTP_204_NO_CONTENT)


# ---------------- CATEGORY CRUD ----------------
@api_view(['GET'])
@token_required
def category_list(request):
    categories = Category.objects.all()
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data)


@api_view(['POST'])
# @parser_classes([MultiPartParser, FormParser]) # this required for file upload or image upload 
@token_required
def category_create(request):
    serializer = BlogSerializer(data=request.data, context={'request': request})


    if serializer.is_valid():
        serializer.save()
        return Response(
            {"message": "Category created successfully", "data": serializer.data},
            status=status.HTTP_201_CREATED
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PATCH', 'DELETE'])
@token_required
def category_detalis(request, pk):
    category = get_object_or_404(Category, id=pk)

    if request.method == 'GET':
        return Response(CategorySerializer(category).data)

    if request.method == 'PATCH':
        data = request.data.copy()
        data["modified_by"] = request.user.id
        serializer = CategorySerializer(category, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    category.delete()
    return Response({"message": "Deleted"}, status=status.HTTP_204_NO_CONTENT)


# ---------------- BLOG CRUD ----------------
@api_view(['GET'])
@token_required
def blog_list(request):
    hashtag = request.query_params.get('hashtags')
    if hashtag:
        blogs = Blog.objects.filter(hashtags__name__icontains=hashtag).distinct()
    else:
        blogs = Blog.objects.all()

    serializer = BlogSerializer(blogs, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@token_required
def blog_create(request):
    serializer = BlogSerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Blog created", "data": serializer.data}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PATCH', 'DELETE'])
@token_required
def blog_detalis(request, pk):
    blog = get_object_or_404(Blog, id=pk)

    if request.method == 'GET':
        return Response(BlogSerializer(blog).data)

    if request.method == 'PATCH':
        serializer = BlogSerializer(blog, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    blog.delete()

# ---------------- COMMENT CRUD ----------------
@api_view(['GET'])
@token_required
def comment_list(request):
    comments = Comment.objects.all()
    serializer = CommentSerializer(comments, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def comment_create(request):
    serializer = CommentSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(
            {"message": "Comment created successfully", "data": serializer.data},
            status=status.HTTP_201_CREATED
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PATCH', 'DELETE'])
@token_required
def comment_detalis(request, pk):
    comment = get_object_or_404(Comment, id=pk)

    if request.method == 'GET':
        return Response(CommentSerializer(comment).data)

    if request.method == 'PATCH':
        data = request.data.copy()
        data["modified_by"] = request.user.id
        serializer = CommentSerializer(comment, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    comment.delete()
    return Response({"message": "Deleted"}, status=status.HTTP_204_NO_CONTENT)


# Create your views here.

