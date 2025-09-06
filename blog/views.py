from rest_framework import viewsets
from rest_framework.decorators import action 
from rest_framework.response import Response 
from .models import Blog, Comment, Like 
from .serializers import BlogSerializer, CommentSerializer

class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer 

    @action(detail=True, methods=['post'])
    def toggle_like(self, request, *args,  **kwargs):
        blog = self.get_object()
        like = Like.objects.filter(blog=blog).first()  

        if like:
            like.delete()
            message = "Unliked"
        else:
            Like.objects.create(blog=blog)  
            message = "Liked"

        return Response({
            "message": message,
            "like_count": blog.likes.count()
        })
    

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

