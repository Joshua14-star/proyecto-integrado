# apps/workshops/models.py
from django.db import models
from django.utils import timezone
from django.urls import reverse

class Workshop(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)
    summary = models.CharField(max_length=300, blank=True)
    description = models.TextField()
    price_clp = models.PositiveIntegerField(default=0, help_text="Precio en CLP (sin separadores).")
    date = models.DateTimeField()
    capacity = models.PositiveIntegerField(default=12)
    # Cambiado para no usar Pillow
    image_path = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        help_text="Ruta de la imagen dentro de static, por ejemplo: 'workshop/imagen1.png'"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    published = models.BooleanField(default=True)

    class Meta:
        ordering = ['date']
        verbose_name = 'Taller'
        verbose_name_plural = 'Talleres'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('workshops:detail', kwargs={'slug': self.slug})

    @property
    def seats_left(self):
        paid = self.enrollments.filter(status='paid').count()
        return max(0, self.capacity - paid)


class Enrollment(models.Model):
    STATUS_PENDING = 'pending'
    STATUS_PAID = 'paid'
    STATUS_CANCELED = 'canceled'
    STATUS_CHOICES = [
        (STATUS_PENDING, 'Pendiente'),
        (STATUS_PAID, 'Pagado'),
        (STATUS_CANCELED, 'Cancelado'),
    ]

    workshop = models.ForeignKey(Workshop, on_delete=models.CASCADE, related_name='enrollments')
    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=STATUS_PENDING)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Inscripción'
        verbose_name_plural = 'Inscripciones'

    def __str__(self):
        return f'{self.name} — {self.workshop.title} ({self.status})'
