import uuid
from django.db import models


CATEGORY_CHOICES = [
    ('pothole',        'Pothole'),
    ('water_leak',     'Water Leak'),
    ('electricity',    'Electricity'),
    ('waste',          'Waste'),
    ('graffiti',       'Graffiti'),
    ('illegal_dumping','Illegal Dumping'),
]

STATUS_CHOICES = [
    ('pending',     'Pending'),
    ('in_progress', 'In Progress'),
    ('completed',   'Completed'),
    ('open',        'Open'),
    ('closed',      'Closed'),
]


class Report(models.Model):
    # Auto-generate a short reference number like #12345
    reference = models.CharField(max_length=10, unique=True, editable=False)

    category    = models.CharField(max_length=30, choices=CATEGORY_CHOICES)
    description = models.TextField(blank=True)
    photo       = models.ImageField(upload_to='reports/', blank=True, null=True)

    # GPS
    latitude    = models.FloatField(default=-26.2041)
    longitude   = models.FloatField(default=28.0473)

    status      = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at  = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.reference:
            # Generate unique 5-digit reference
            self.reference = str(uuid.uuid4().int)[:5]
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Report #{self.reference} – {self.get_category_display()} [{self.get_status_display()}]"

    class Meta:
        ordering = ['-created_at']
