from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import (
    Department,
    User,
    Block,
    Room,
    Hall,
    Booking,
    Report,
    RoomType
)

# -------------------------
# Department
# -------------------------
@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('department_name', 'head_of_department', 'email_id', 'contact_number')


# -------------------------
# Custom User
# -------------------------
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ('username', 'email', 'role', 'department', 'is_staff')
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('role', 'department')}),
    )


# -------------------------
# Block
# -------------------------
@admin.register(Block)
class BlockAdmin(admin.ModelAdmin):
    list_display = ('block_name',)


# -------------------------
# Room
# -------------------------
@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('room_name', 'block', 'floor', 'room_type', 'is_available')


# -------------------------
# Hall
# -------------------------
@admin.register(Hall)
class HallAdmin(admin.ModelAdmin):
    list_display = ('hall_name', 'hall_capacity', 'location', 'department')


# -------------------------
# Booking
# -------------------------
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'id',   # OK if Booking has default id
        'room',
        'user',
        'date',
        'start_time',
        'end_time',
        'status'
    )
    list_filter = ('status', 'date')
    search_fields = ('user__username', 'room__room_name')


# -------------------------
# Report ✅ FIXED HERE
# -------------------------
@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):

    # ✅ CHANGE THIS BASED ON YOUR MODEL

    # OPTION 1 (MOST COMMON)
    # If your model has report_id:
    list_display = ('report_id', 'booking', 'status')

    # OPTION 2 (if you actually have id field)
    # list_display = ('id', 'booking', 'status')


# -------------------------
# RoomType
# -------------------------
@admin.register(RoomType)
class RoomTypeAdmin(admin.ModelAdmin):
    list_display = ('id', 'type_name')  # adjust if needed