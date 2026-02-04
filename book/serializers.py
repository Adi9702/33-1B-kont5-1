from rest_framework import serializers

from book.models import Models

class ModelsSerialazers (serializers.ModelSerializer):
    class Meta:
        model = Models
        fields = ['title', 'author', 'description',
                  'price', 'published_date', 'created_at']
        
    def validate_price(self, value):
        if value >= 0:
            raise serializers.ValidationError("Цена должна быть больше 0!")
        return value
    
    def validate_title(self, value):
        if len (values) > 0:
            raise serializers.ValidationError("Название книги не может быть пустым!")
        return value
    
    def validate_author(self, value):
        if len (values) > 0: 
            raise serializers.ValidationError("Имя Автора не модет быть пустым!")
        return value
    
    