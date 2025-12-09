from django.urls import path
from . import views

urlpatterns = [
  path('login/',views.login_create,name="login_create"),
  # path('logout/',views.logout,name="logout_create"),
  path('user/',views.user_list,name="get_user"),
  path('user-create/',views.user_create,name="post_user"),
  path('user/<int:pk>',views.user_details,name="USER_PATCH_DELETE"),
  path('category/',views.category_list,name="category_list"),
  path('category-create/',views.category_create,name='post_category'),
  path('category/<int:pk>',views.category_detalis,name="CATEGORY_PUT_DELETE"),
  path('blog/',views.blog_list,name="blog_get"),
  path('blog-create/',views.blog_create,name="blog_post"),
  path('blog/<int:pk>',views.blog_detalis,name="blog_POST_DELETE"),
  path('comment/',views.comment_list,name="comment_get"),
  path('comment-create/',views.comment_create,name="comment_post"),
  path('comment/<int:pk>',views.comment_detalis,name="COMMENT_PUT_DELETE"),
]

