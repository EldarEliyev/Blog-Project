from rest_framework import serializers
from.models import Blog, Comment

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment 
        fields = ['id', 'comment', 'blog', 'created_at', 'updated_at']

class BlogSerializer(serializers.ModelSerializer):
    like_count = serializers.SerializerMethodField()
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Blog 
        fields = ["id",  "title",  "description",  "created_at",  "like_count",  "comments"]

    def get_like_count(self, obj):
        return obj.likes.count()
    
    