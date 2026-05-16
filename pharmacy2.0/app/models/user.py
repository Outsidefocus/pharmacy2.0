from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, Float, Enum, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from datetime import datetime

from app.database import Base
import enum

class UserRole(enum.Enum):
  ADMIN = 'admin'
  USER = 'user'
  PHARMACIST = 'pharmacist'
  TECHNICIAN = 'technician'
  CASHIER = 'cashier'
  INVENTORY_MANAGER = 'inventory manager'
  CUSTOMER = 'customer'
  MANAGER = 'manager'

class User(Base):
  __tablename__ = 'user'
  id = Column(Integer, primary_key=True, index=True)
  username = Column(String, unique=True, index=True, nullable=False)
  email = Column(String, unique=True, index=True, nullable=False)
  password_hash = Column(String(255), nullable=False)

  first_name = Column(String(100), nullable=False)
  last_name = Column(String(100), nullable=False)
  phone = Column(String(10), nullable=False)
  mobile = Column(String(10), nullable=False)

  address = Column(Text)
  city = Column(String(100))
  state = Column(String(100))
  zip_code = Column(String(100))
  country = Column(String(100))

  role = Column(Enum(UserRole), default=UserRole.PHARMACIST)
  employee_id = Column(String(100), nullable=False)
  department = Column(String(100))
  designation = Column(String(100))

  license_number = Column(String(100))
  license_expiration_date = Column(DateTime)
  certification = Column(JSON)

  hire_date = Column(DateTime)
  termination_date = Column(DateTime)
  salary = Column(Float)
  employment_type = Column(String(100))

  shift_start = Column(String(10))
  shift_end = Column(String(10))
  working_days = Column(JSON)
  permissions = Column(JSON)

  is_active = Column(Boolean, default=True)
  is_verified = Column(Boolean, default=False)
  is_superuser = Column(Boolean, default=False)

  last_login = Column(DateTime(timezone=True))
  failed_login_attempts = Column(Integer, default=0)
  locked_until = Column(DateTime(timezone=True))

  language = Column(String(10), default='en')
  timezone = Column(String(50), default='UTC')
  theme = Column(String(20), default='light')


  emergency_contact_name = Column(String(100))
  emergency_contact_email = Column(String(100))
  emergency_contact_phone = Column(String(100))
  emergency_contact_address = Column(Text)
  emergency_contact_relation = Column(String(100))

  date_of_birth = Column(DateTime)
  created_at = Column(DateTime(timezone=True), server_default=func.now())
  updated_at = Column(DateTime(timezone=True), onupdate=func.now())


  created_orders = relationship('Order', foreign_keys="[Order.pharmacist_id]", back_populates="pharmacist")
  verified_orders = relationship("Order", foreign_keys="[Order.verified_by]", back_populates="verifier")
  collected_payment = relationship("Payment", foreign_keys="[payment.collected_by]", back_populates="collector")
  verified_payment = relationship("Payment", foreign_keys="[payment.verified_by]", back_populates="verifier")

  @property
  def full_name(self):
    return f'{self.first_name} {self.last_name}'

  def has_permission(self, permission: str) -> bool:
    """
    cheack if user has specified permission
    :param permission:
    :return:
    """
    if self.permissions and permission in self.permissions:
      return True

    roles_permissions = {
      UserRole.ADMIN: ["all"],
      UserRole.INVENTORY_MANAGER: [
        "view_reports", "manage_inventory", "manage_orders", "manage_payments,manage_customers",
      ],
      UserRole.PHARMACIST: [
        "dispense_medication", "verify_prescription", "manage_orders", "view_inventory",
      ],
      UserRole.TECHNICIAN: [
        "view_inventory", "prepare_orders"
      ],
      UserRole.CUSTOMER: [
        "view_own_orders", "make_payments",
      ],
      UserRole.MANAGER: [
        "view_reports", "manage_inventory", "manage_orders", "manage_payments,manage_customers",
      ],
    }
    return permission in roles_permissions.get(self.role, [])

  def is_locked(self):
    """check if user is locked"""

    if self.locked_until and self.ocked_until > datetime.now():
      return True
    return False