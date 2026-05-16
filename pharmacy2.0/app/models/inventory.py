from sqlalchemy import Column, String, Integer, Float, DateTime, Text, ForeignKey, Boolean, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
import enum

class StackMovementType(enum.Enum):
  PURCHASE = "purchase"
  SALE = "sale"
  RETURN = "return"
  ADJUSTMENT = "adjustment"
  TRANSFER = "transfer"
  DAMAGE = "damage"
  EXPIRED ="expired"

class Inventory(Base):
  __tablename__ = 'inventory_items'
  id = Column(Integer, primary_key=True, index=True)
  product_id = Column(Integer, ForeignKey('product.id'), nullable=False)
  batch_id = Column(Integer, ForeignKey('product_batches.id'), nullable=False)
  quantity = Column(Integer, nullable=False, default=0)
  reserved_quantity = Column(Integer, nullable=False, default=0)   # For pending orders

  # Location tracking
  shelf_location = Column(String(100))
  warehouse_id = Column(Integer, ForeignKey('warehouse.id'), nullable=False)

  # Status
  is_active = Column(Boolean, default=True)
  last_restocked = Column(DateTime)
  next_restocked_date = Column(DateTime)

  # Metrics
  turnover_rate = Column(Float, default=0.0)
  days_in_stock = Column(Integer, default=0)

  created_at = Column(DateTime(timezone=True), default=func.now())
  updated_at = Column(DateTime(timezone=True), default=func.now())

  # Relationship
  product = relationship('Product', back_populates='inventory_items')
  batch = relationship('ProductBatch')
  warehouse = relationship('Warehouse')
  movements = relationship('StockMovement', back_populates='inventory')

  @property
  def available_quantity(self):
    return self.quantity - self.reserved_quantity

  def update_turnover_rate(self, sales_quantity: int, period_days: int = 365):
    """
    Update the turnover_rate based on the sales_quantity and period_days.
    :param sales_quantity:
    :param period_days:
    :return: 0
    """
    avg_inventory = self.quantity / 2 if self.quantity > 0 else 1
    self.turnover_rate = (sales_quantity / avg_inventory) * (365 / period_days)


class StockMovement(Base):
  __tablename__ = 'stock_movements'
  id = Column(Integer, primary_key=True, index=True)
  inventory_item_id = Column(Integer, ForeignKey('inventory_items.id'), nullable=False)
  movement_type = Column(Enum(StackMovementType), nullable=False)
  quantity = Column(Integer, nullable=False)
  previous_quantity = Column(Integer)
  new_quantity = Column(Integer)


  reference_id = Column(Integer)
  reference_type = Column(String(50))

  reason =Column(String(500))
  notes = Column(Text)
  user_id = Column(Integer, ForeignKey('user.id'), nullable=False)

  created_at = Column(DateTime(timezone=True), default=func.now())

  inventory_item = relationship('InventoryItem', back_populates='stock_movements')


class Warehouse(Base):
  __tablename__ = 'warehouses'
  id = Column(Integer, primary_key=True, index=True)
  name = Column(String(100), nullable=False)
  code = Column(String(50), unique=True)
  location = Column(String(100))
  address = Column(Text)
  contact_person = Column(String(100))
  contact_email = Column(String(100))
  contact_phone = Column(String(100))

  total_capacity = Column(Integer)
  used_capacity = Column(Integer)
  is_active = Column(Boolean, default=True)

  inventory_items = relationship('InventoryItem', back_populates='warehouse')


