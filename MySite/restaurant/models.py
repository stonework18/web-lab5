from django.db import models

class MenuCategory(models.Model):
    name = models.CharField(max_length=150, db_index=True, verbose_name='Название категории')
    order = models.PositiveIntegerField(default=0, db_index=True, verbose_name='Порядок отображения')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Категория меню'
        verbose_name_plural = 'Категории меню'
        # Сортировка по порядку отображения, а если он одинаковый — по названию
        ordering = ['order', 'name']


class Dish(models.Model):
    name = models.CharField(max_length=200, verbose_name='Название блюда')
    description = models.TextField(blank=True, verbose_name='Описание')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    weight = models.PositiveIntegerField(verbose_name='Вес (г)')
    photo = models.ImageField(upload_to='dishes/%Y/%m/%d', blank=True, verbose_name='Фото')
    
    # Связь "многие к одному" с защитой от удаления
    category = models.ForeignKey(
        MenuCategory, 
        on_delete=models.PROTECT, 
        verbose_name='Категория'
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Блюдо'
        verbose_name_plural = 'Блюда'
        ordering = ['name']