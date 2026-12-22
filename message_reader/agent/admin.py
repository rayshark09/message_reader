from django.contrib import admin 
from .models import (
    EngagedVisitor,
    Customer,
    Employee,
    Conversation,
    Message,
    SenderIdentity,
    Product,
    Order,
    OrderItem,
    OrderWarning,
    WorkflowRun,
    Notification,
    NotificationContent,
)

@admin.register(EngagedVisitor) 
class EngagedVisitorAdmin(admin.ModelAdmin): 
    list_display = ("id", "session_id", "first_seen_at")

@admin.register(Customer) 
class CustomerAdmin(admin.ModelAdmin): 
    list_display = ("id", "nom", "prenom", "email", "phone")

@admin.register(Employee) 
class EmployeeAdmin(admin.ModelAdmin): 
    list_display = ("id", "username", "nom", "prenom")

@admin.register(Conversation) 
class ConversationAdmin(admin.ModelAdmin): 
    list_display = ("id", "employee", "customer", "engagedVisitor", "created_at")

@admin.register(Message) 
class MessageAdmin(admin.ModelAdmin): 
    list_display = ("id", "conversation", "sender", "sent_at")

@admin.register(SenderIdentity) 
class SenderIdentityAdmin(admin.ModelAdmin): 
    list_display = ( "id", "sender_type", "engaged_visitor", "customer", "employee", )

@admin.register(Product) 
class ProductAdmin(admin.ModelAdmin): 
    list_display = ("id", "title", "sku", "price", "category", "is_active")

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "conversation", "customer", "status", "payment_status", "total_amount", "created_at")

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "product", "quantity", "unit_price")

@admin.register(OrderWarning)
class OrderWarningAdmin(admin.ModelAdmin):
    list_display = ("id", "conversation", "state", "missing_fields", "resolved_order", "created_at")

@admin.register(WorkflowRun)
class WorkflowRunAdmin(admin.ModelAdmin):
    list_display = ("id", "conversation", "step", "outcome", "duration_ms", "created_at")

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ("id", "content", "conversation", "read", "created_at")

@admin.register(NotificationContent)
class NotificationContentAdmin(admin.ModelAdmin):
    list_display = ("id", "type", "order", "order_warning", "conversation", "created_at")