from django.db import models

class ClothType(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class ClothSize(models.Model):
    size_label = models.CharField(max_length=20)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.size_label


class ClothingItem(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='clothes/', blank=True, null=True)
    cloth_type = models.ForeignKey(ClothType, on_delete=models.CASCADE)
    cloth_size = models.ForeignKey(ClothSize, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

