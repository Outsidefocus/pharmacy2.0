from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, Float, ForeignKey, Enum, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from datetime import datetime
from app.database import Base
import enum

class PaymentMethod(enum.Enum):
  CASH = 'Cash'
  CREDIT_CARD = 'Credit Card'
  DEBIT_CARD = 'Debit Card'
  BANK_TRANSFER = 'Bank Transfer'
  MOBILE_MONEY = 'Mobile Money'
  INSURANCE = 'Insurance'
  LOYALTY_POINTS = 'Loyalty Points'
  ONLINE = 'Online'

class PaymentStatus(enum.Enum):
  PENDING = 'Pending'
  COMPLETED = 'Completed'
  FAILED = 'Failed'
  REFUNDED = 'Refunded'
  PARTIALLY_REFUNDED = 'Partially Refunded'

class Payment(Base):
  __tablename__ = 'payments'
  id = Column(Integer, primary_key=True, index=True)
  payment_reference = Column(String(100), index=True, unique=True)
  order_id = Column(Integer, ForeignKey('orders.id'))
  invoice_id = Column(Integer, ForeignKey('invoices.id'))

  customer_id = Column(Integer, ForeignKey('customers.id'))
  customer_name = Column(String(100))

  payment_method = Column(Enum(PaymentMethod), nullable=False)
  payment_status = Column(Enum(PaymentStatus), default=PaymentStatus.PENDING)

  amount = Column(Float, nullable=False)
  currency = Column(String(10), default='USD')
  transaction_fee = Column(Float, default=0.0)
  net_amount = Column(Float, nullable=False)

  gateway_reference = Column(String(100))
  gateway_response = Column(JSON)
  gateway_name = Column(String(100))

  card_last_four = Column(String(4))
  card_type = Column(String(100))
  card_expiration_date = Column(String(10))

  bank_name = Column(String(100))
  account_number = Column(String(50))
  transaction_id = Column(String(10))

  cheque_number = Column(String(100))
  cheque_date = Column(DateTime)
  bank_name_cheque = Column(String(100))

  insurance_province = Column(String(100))
  insurance_policy = Column(String(100))
  claim_number = Column(Float, default=0.0)
  insurance_amount = Column(Float, default=0.0)
  patient_amount = Column(Float, default=0.0)

  payment_date = Column(DateTime(timezone=True), server_default=func.now())
  processed_date = Column(DateTime(timezone=True))
  refund_date = Column(DateTime(timezone=True))

  collected_by = Column(Integer, ForeignKey('user.id'))
  verified_by = Column(Integer, ForeignKey('user.id'))

  is_verified = Column(Boolean, default=False)
  verification_notes = Column(Text)
  notes = Column(Text)

  is_refund = Column(Boolean, default=False)
  original_payment_id = Column(Integer, ForeignKey('payments.id'))
  refund_reason = Column(Text)

  created_at = Column(DateTime(timezone=True), server_default=func.now())
  updated_at = Column(DateTime(timezone=True), onupdate=func.now())

  order = relationship("Order", back_populates="payments")
  customer = relationship("Customer", back_populates="payments")
  invoice = relationship("Invoice", back_populates="payments")
  collector= relationship("User", foreign_keys=[collected_by])
  verifier = relationship("User", foreign_keys=[verified_by])
  original_payment = relationship("Payment", remote_side=[id])
  refund = relationship("Refund", back_populates="original_payment")


class Invoice(Base):
  __tablename__ = 'invoices'
  id = Column(Integer, primary_key=True, index=True)
  invoice_number = Column(String(100), index=True, unique=True)
  order_id = Column(Integer, ForeignKey('orders.id'))
  customer_id = Column(Integer, ForeignKey('customers.id'))

  invoice_date = Column(DateTime(timezone=True), server_default=func.now())
  due_date = Column(DateTime(timezone=True))

  subtotal = Column(Float, default=0.0)
  tax_amount = Column(Float, default=0.0)
  discount_amount = Column(Float, default=0.0)
  total_amount = Column(Float, default=0.0)
  amount_paid = Column(Float, default=0.0)
  amount_due = Column(Float, default=0.0)

  status = Column(String(100), default='PENDING')
  is_overdue = Column(Boolean, default=False)

  payment_term = Column(String(200))
  late_fee_percentage = Column(Float, default=0.0)
  late_fee_amount = Column(Float, default=0.0)

  billing_address = Column(Text)
  billing_email = Column(String(100))

  notes = Column(Text)
  terms_and_conditions = Column(String(100))

  sent_date = Column(DateTime(timezone=True))
  paid_date = Column(DateTime(timezone=True))
  canceled_date = Column(DateTime(timezone=True))

  created_at = Column(DateTime(timezone=True), server_default=func.now())
  updated_at = Column(DateTime(timezone=True), onupdate=func.now())


  order = relationship("Order", back_populates="invoices")
  customer = relationship("Customer")
  payment = relationship("Payment", back_populates="invoices")

  def calculate_due_amount(self):
    """calculate due amount and update status."""

    self.amount_due = self.total_amount - self.amount_paid
    if self.amount_due <= 0:
      self.status = 'Paid'
    elif self.amount_due > 0:
      self.status = 'Partially Paid'

    if self.due_date and datetime.today() > self.due_date and self.amount_due > 0:
      self.is_overdue = True
      if self.late_fee_percentage > 0:
        self.late_fee_amount = self.amount_due * (self.late_fee_percentage / 100)
        self.total_amount += self.late_fee_amount
        self.amount_due += self.late_fee_amount



class Expense(Base):
  __tablename__ = 'expenses'
  id = Column(Integer, primary_key=True, index=True)
  expense_number = Column(String(100), index=True, unique=True)

  category = Column(String(100))

  description = Column(Text, nullable=False)
  amount = Column(Float, default=0.0)
  currency = Column(String(10), default='EUR')

  vendor_name = Column(String(100))
  vendor_contact = Column(String(100))
  vendor_email = Column(String(100))

  payment_method = Column(String(100))
  payment_status = Column(String(100), default='PENDING')
  paid_date = Column(DateTime(timezone=True))

  receipt_number = Column(String(100), index=True, unique=True)
  receipt_image_url = Column(String(500))

  approved_by = Column(Integer, ForeignKey('user.id'))
  approved_date = Column(DateTime(timezone=True))

  is_recurring = Column(Boolean, default=False)
  recurrence_pattern = Column(String(100))
  next_due_date = Column(DateTime(timezone=True))

  department = Column(String(100))
  project_code = Column(String(100))

  is_tax_deducted = Column(Boolean, default=False)
  tax_amount = Column(Float, default=0.0)

  created_at = Column(DateTime(timezone=True), server_default=func.now())
  updated_at = Column(DateTime(timezone=True), onupdate=func.now())
