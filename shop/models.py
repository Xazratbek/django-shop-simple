from django.db import models
from utils.models import BaseModel
from django.utils.text import slugify

class Category(BaseModel):
    name = models.CharField(max_length=100,verbose_name="Kategoriya nomi",db_index=True)
    slug = models.SlugField(verbose_name="Slug masalan: python django -> python-django",unique=True,auto_created=True, editable=False)

    class Meta:
        ordering = ("name",)
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        self.slug = slugify(self.name)
        super(Category, self).save(*args, **kwargs)


class Product(BaseModel):
    category = models.ForeignKey(Category, related_name="products",verbose_name="Kategoriya",on_delete=models.CASCADE)
    name = models.CharField(max_length=150,verbose_name="Mahsulot nomi")
    price = models.DecimalField(verbose_name="Narxlar",decimal_places=2,max_digits=10,db_index=True)
    slug = models.SlugField(verbose_name="Slug masalan: python django -> python-django",unique=True,auto_created=True, editable=False)
    description = models.TextField(verbose_name="Mahsulot haqida",blank=True)
    available = models.BooleanField(default=True,verbose_name="Mahsulot mavjudmi ?")

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        self.slug = slugify(self.name)
        super(Product, self).save(*args, **kwargs)

    class Meta:
        ordering = ("name",)
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"

class ProducImages(BaseModel):
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name="images")
    image = models.ImageField(verbose_name="Mahsulot rasmi",upload_to="media/products/%Y/%m/%d",blank=True)
