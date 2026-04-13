from django.db import models
from django.contrib.auth.models import AbstractUser

# -------------------------
# Department Model
# -------------------------
class Department(models.Model):
    department_name = models.CharField(max_length=200)
    head_of_department = models.CharField(max_length=200)
    email_id = models.EmailField()
    contact_number = models.CharField(max_length=15)

    def __str__(self):
        return self.department_name


# -------------------------
# Custom User Model
# -------------------------
class User(AbstractUser):

    ROLE_CHOICES = (
        ('principal', 'Principal'),
        ('hod', 'HOD'),
        ('staff', 'Staff'),
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    def __str__(self):
        return self.username


# -------------------------
# Block Model
# -------------------------
class Block(models.Model):
    block_name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.block_name


# -------------------------
# RoomType Model
# -------------------------
class RoomType(models.Model):
    type_name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.type_name


# -------------------------
# Room Model
# -------------------------
class Room(models.Model):

    FLOOR_CHOICES = [
        ('Ground', 'Ground'),
        ('First', 'First'),
        ('Second', 'Second'),
        ('Third', 'Third'),
    ]

    room_name = models.CharField(max_length=100)
    room_capacity = models.IntegerField()

    block = models.ForeignKey(Block, on_delete=models.CASCADE)

    floor = models.CharField(max_length=20, choices=FLOOR_CHOICES)

    room_type = models.ForeignKey(RoomType, on_delete=models.CASCADE)

    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.room_name} ({self.room_type})"


# -------------------------
# Hall Model
# -------------------------
class Hall(models.Model):
    hall_id = models.AutoField(primary_key=True)
    hall_name = models.CharField(max_length=100)
    hall_capacity = models.IntegerField()
    location = models.CharField(max_length=200)

    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    def __str__(self):
        return self.hall_name


# -------------------------
# Booking Model
# -------------------------
class Booking(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    purpose = models.TextField(null=True, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    def __str__(self):
        return f"Booking {self.id} - {self.status}"


# -------------------------
# Report Model ✅ FIXED
# -------------------------
class Report(models.Model):

    STATUS_CHOICES = (
        ('open', 'Open'),
        ('resolved', 'Resolved'),
    )

    report_id = models.AutoField(primary_key=True)

    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)

    issue_description = models.TextField()
    reported_at = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='open'
    )

    def __str__(self):
        return f"Report {self.report_id}"   # ✅ FIXED HERE