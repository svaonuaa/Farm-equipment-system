
from django.conf import settings
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Название")
    description = models.TextField(blank=True, verbose_name="Описание")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


class Equipment(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="equipment",
        verbose_name="Категория"
    )
    name = models.CharField(max_length=150, verbose_name="Название")
    description = models.TextField(blank=True, verbose_name="Описание")
    total_quantity = models.PositiveIntegerField(
        default=0, verbose_name="Общее количество"
    )
    available_quantity = models.PositiveIntegerField(
        default=0, verbose_name="Доступное количество"
    )

    class Meta:
        verbose_name = "Инвентарь"
        verbose_name_plural = "Инвентарь"

    def __str__(self):
        return self.name


class Request(models.Model):
    class Status(models.TextChoices):
        NEW = "new", "Новая"
        APPROVED = "approved", "Одобрена"
        REJECTED = "rejected", "Отклонена"
        ISSUED = "issued", "Выдана"
        RETURN_PENDING = "return_pending", "Ожидает подтверждения возврата"
        RETURNED = "returned", "Возвращена"

    employee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="equipment_requests",
        verbose_name="Сотрудник"
    )
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name="Дата создания"
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
        verbose_name="Статус"
    )
    rejection_reason = models.TextField(
        blank=True, verbose_name="Причина отказа"
    )

    class Meta:
        verbose_name = "Заявка"
        verbose_name_plural = "Заявки"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Заявка №{self.pk}"


class RequestItem(models.Model):
    request = models.ForeignKey(
        Request,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name="Заявка"
    )
    equipment = models.ForeignKey(
        Equipment,
        on_delete=models.PROTECT,
        related_name="request_items",
        verbose_name="Инвентарь"
    )
    quantity = models.PositiveIntegerField(verbose_name="Количество")

    class Meta:
        verbose_name = "Позиция заявки"
        verbose_name_plural = "Позиции заявок"

    def __str__(self):
        return f"{self.equipment} — {self.quantity} шт."
