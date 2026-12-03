from django.db import models

# Create your models here.
class products (models.Model):
    product_id = models.IntegerField(primary_key=True)
    product_name = models.CharField(max_length=20)
    price = models.FloatField()
    stock = models.IntegerField()
    category = models.ForeignKey('category',on_delete=models.SET_NULL,null=True)
    image=models.ImageField(upload_to='images/',null = True)
    def __str__(self):
        return self.product_name

class category(models.Model):
    category_id = models.IntegerField(primary_key=True)
    cat_name = models.CharField(max_length=25)

    def __str__(self):
        return self.cat_name
    
     




