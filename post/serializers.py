from rest_framework import serializers
from .models import *

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = '__all__'
        # fields = ('id', 'name', 'content', 'created_at', 'updated_at')

class CommentSerializer(serializers.ModelSerializer):
    writer = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Comment
        fields = '__all__'
        read_only_fields = ['post', 'writer']

class PostSerializer(serializers.ModelSerializer):
    id = serializers.CharField(read_only=True)
    writer = serializers.StringRelatedField(read_only=True)
    created_at = serializers.CharField(read_only=True)
    updated_at = serializers.CharField(read_only=True)

    comments = serializers.SerializerMethodField(read_only=True)
    tags = serializers.SerializerMethodField(read_only=True)
    image = serializers.ImageField(use_url=True, required=False)

    def get_comments(self, instance):
        serializer = CommentSerializer(instance.comments, many=True)
        return serializer.data

    def get_tags(self, instance):
        tags = instance.tags.all()
        return [tag.name for tag in tags]
    
    
    class Meta:
        model = Post
        fields = ['id', 'writer', 'name', 'content', 'created_at', 'updated_at', 'tags', 'image', 'comments', 'click_num', 'like_num']
        # fields = '__all__'
        # fields = ('id', 'name', 'content', 'created_at', 'updated_at')

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = '__all__'

class PostListSerializer(serializers.ModelSerializer):
    comments_count = serializers.SerializerMethodField()
    tags = serializers.SerializerMethodField()
    writer = serializers.StringRelatedField(read_only=True)

    def get_comments_count(self, instance):
        return instance.comments.count()

    def get_tags(self, instance):
        return [
            tag.name
            for tag in instance.tags.all()
        ]

    class Meta:
        model = Post
        fields = [
            "id",
            "writer",
            "name",
            "content",
            "created_at",
            "updated_at",
            "tags",
            "image",
            "comments_count",
            "like_num",
        ]