from sqlalchemy import Column, String, Integer, Float, DateTime, Text, ForeignKey, Boolean, Enum, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
import enum

class OrderStatus(enum.Enum):
  PENDING = "pending"
  CONFIRMED = "confirmed"
  PROCESSING = "processing"
  READY_FOR_PICKUP = "ready_for_pickup"
  OUT_FOR_DELIVERY = "out_for_delivery"
  COMPLETED = "completed"
  CANCELED = "canceled"
  REFUNDED = "refunded"

class PaymentStatus(enum.Enum):
  PENDING = "pending"
  PARTIAL ="partial"
  PAID = "paid"
  FAILED = "failed"
  REFUNDED = "refunded"

class OrderType(enum.Enum):
  WALKING = "Walking"
  ONLINE = "Online"
  PRESCRIPTION = "Prescription"
  WHOLESALE = "Wholesale"

class Order(Base):
  __tablename__ = "orders"
  id = Column(Integer, primary_key=True, index=True)
  order_number = Column(String(100), index=True, unique=True)

  customer_id = Column(Integer, ForeignKey("customers.id"))
  customer_name = Column(String(100))
  customer_email = Column(String(100))
  customer_address = Column(String(100))
  customer_phone = Column(String(100))

  order_type = Column(Enum(OrderType), default=OrderType.WALKING)
  prescription_id = Column(Integer, ForeignKey("prescriptions.id"))

  status = Column(Enum(OrderStatus), default=OrderStatus.PENDING)
  payment_status = Column(Enum(PaymentStatus), default=PaymentStatus.PENDING)

  subtotal = Column(Float, default=0.0)
  tax_amount = Column(Float, default=0.0)
  discount = Column(Float, default=0.0)
  shipping_amount = Column(Float, default=0.0)
  total_amount = Column(Float, default=0.0)
  amount_paid = Column(Float, default=0.0)
  amount_due = Column(Float, default=0.0)

  payment_method = Column(String(100))
  payment_reference = Column(String(200))

  delivery_address = Column(Text)
  delivery_city = Column(String(100))
  delivery_state = Column(String(100))
  delivery_zip = Column(String(100))
  delivery_instruction = Column(Text)
  shipping_address = Column(Text)

  pickup_location = Column(String(100))
  estimated_pick_time = Column(DateTime)

  pharmacy_branch_id = Column(Integer, ForeignKey("pharmacy_branch.id"))
  pharmacist_id = Column(Integer, ForeignKey("users.id"))

  prescription_verified = Column(Boolean, default=False)
  verified_by = Column(Integer, ForeignKey("users.id"))
  verification_date = Column(DateTime)


  order_date = Column(DateTime(timezone=True), server_default=func.now())
  expected_delivery_date = Column(DateTime)
  completed_date = Column(DateTime)
  canceled_date = Column(DateTime)

  notes = Column(Text)
  cancellation_reason = Column(Text)
  internal_note = Column(Text)

  created_at = Column(DateTime(timezone=True), server_default=func.now())
  updated_at = Column(DateTime(timezone=True), onupdate=func.now())


  customer = relationship("Customer", back_populates="orders")
  prescription = relationship("Prescription", back_populates="orders")
  order_item = relationship("OrderItem", back_populates="orders")
  payment = relationship("Payment", back_populates="orders")
  pharmacy_branch = relationship("PharmacyBranch")
  pharmacist = relationship("User", foreign_keys=[pharmacist_id])
  verifier = relationship("User", foreign_keys=[verified_by])

  def calculate_total(self):
    """Calculate the total amount of the order."""
    self.subtotal = sum(item.subtotal for item in self.order_items)
    self.total_amount = self.subtotal + self.tax_amount + self.shipping_amount - self.discount
    self.amount_due = self.total_amount - self.amount_paid

class OrderItem(Base):
  __tablename__ = "order_items"
  id = Column(Integer, primary_key=True, index=True)
  order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
  product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
  prescription_item_id = Column(Integer, ForeignKey("prescriptions_items.id"), nullable=False)

  product_name = Column(String(100))
  product_sku = Column(String(100))
  batch_number = Column(String(100))

  unit_price = Column(Float, nullable=False)
  quantity = Column(Integer, nullable=False, default=1)
  discount_percentage = Column(Float, default=0.0)
  tax_percentage = Column(Float, default=0.0)
  tax_amount = Column(Float, default=0.0)
  discount_amount = Column(Float, default=0.0)
  subtotal = Column(Float, default=0.0)

  inventory_item_id = Column(Integer, ForeignKey("inventory_items.id"))
  picked_quantity = Column(Integer, default=0)
  dispensed_quantity = Column(Integer, default=0)


  status = Column(String(100), default="PENDING")

  is_substituted = Column(Boolean, default=False)
  original_product_id = Column(Integer, ForeignKey("products.id"))
  substitution_reason = Column(Text)

  created_at = Column(DateTime(timezone=True), server_default=func.now())

  order = relationship("Order", back_populates="order_items")
  product = relationship("Product", back_populates="order_items", foreign_keys=[product_id])
  prescription_item = relationship("PrescriptionItem")
  inventory_item = relationship("InventoryItem")
  original_product = relationship("Product", foreign_keys=[original_product_id])


  def calculate_subtotal(self):
    """Calculate the subtotal amount of the order."""
    base_amount = self.unit_price * self.quantity
    self.discount_amount = base_amount * (self.discount_percentage / 100)
    self.tax_amount = (base_amount - self.discount_amount) * self.tax_percentage / 100
    self.subtotal = base_amount - self.discount_amount + self.tax_amount
    return self.subtotal



class PharmacyBranch(Base):
  __tablename__ = "pharmacy_branches"
  id = Column(Integer, primary_key=True, index=True)
  branch_code = Column(String(50), unique=True, index=True)
  branch_name = Column(String(50), unique=True, index=True)

  address = Column(Text)
  city = Column(String(100))
  state = Column(String(100))
  zip_code = Column(String(100))
  country = Column(String(100))
  phone = Column(String(20))
  email = Column(String(100))


  opening_time = Column(String(100))
  closing_time = Column(String(100))
  working_days = Column(JSON)

  services_offered = Column(JSON)

  pharmacist_in_charge = Column(String(100))
  manager_id = Column(Integer, ForeignKey("users.id"))

  is_active = Column(Boolean, default=True)

  has_inventory = Column(Boolean, default=True)

  created_at = Column(DateTime(timezone=True), server_default=func.now())
  updated_at = Column(DateTime(timezone=True), onupdate=func.now())

  order = relationship("Order", back_populates="pharmacy_branches")
  manager = relationship("User", foreign_keys=[manager_id])









