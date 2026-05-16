from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, Float, ForeignKey, ColumnElement
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Product(Base):
  __tablename__ = "products"
  id = Column(Integer, primary_key=True, index=True)
  name = Column(String(200), nullable=False)
  generic_name = Column(String(200))
  brand = Column(String(100))
  category = Column(String(100)) #e.g, Antibiotics, Pain Relief
  description = Column(Text)
  sku = Column(String(100), unique=True, index=True)
  barcode = Column(String(100), unique=True, index=True)
  unit = Column(String(50)) #e.g, tablets, bottle, tube
  package_size = Column(Integer) #e.g, 10 tablets per package
  requires_prescription = Column(Boolean, default=False)

  cost_price = Column(Float, nullable=False)
  selling_price = Column(Float, nullable=False)
  discount_price = Column(Float, nullable=False)
  quantity = Column(Integer)

  min_stock_level = Column(Integer, nullable=10)
  max_stock_level = Column(Integer, nullable=100)

  supplier_id = Column(Integer, ForeignKey('suppliers.id'))
  manufacturer = Column(String(100))

  drug_schedule = Column(String(100))
  therapeutic_class = Column(String(200))

  created_at = Column(DateTime(timezone=True), default=func.now())
  updated_at = Column(DateTime(timezone=True), onupdate=func.now())

  inventory_items = relationship("InventoryItem", back_populates="product")
  order_items = relationship("OrderItem", back_populates="product")
  batches = relationship("ProductBatch", back_populates="product")
  suppliers = relationship("Supplier", back_populates="product")



  def calculate_profit_margin(self) ->float:
    """Calculate the product profit margin"""
    if self.cost_price > 0:
      return ((self.selling_price - self.cost_price) / self.cost_price) * 100
    return 0.0


class ProductBatch(Base):
  __tablename__ = "product_batches"
  id = Column(Integer, primary_key=True, index=True)
  product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
  batch_number = Column(String(100), nullable=False, unique=True)
  manufacturing_date = Column(DateTime)
  expiration_date = Column(DateTime, nullable=False)
  quantity_received = Column(Integer, nullable=False)
  purchase_price = Column(Float, nullable=False)

# storage
  storage_location = Column(String(100))
  storage_condition = Column(String(200)) #e.g, "Store at 2-8sC"
  storage_unit = Column(String(50))

  # Status
  status = Column(String(100), nullable=False, default="ACTIVE")

  created_at = Column(DateTime(timezone=True), default=func.now())

  # Relationship
  products = relationship("Product", back_populates="batches")

  def is_expired(self) -> ColumnElement[bool]:
    from datetime import datetime
    return datetime.now() > self.expiration_date

  def days_to_expiration(self) -> int:
    from datetime import datetime
    if self.expiration_date:
      delta = datetime.now() - self.expiration_date
      return delta.days
    return 0




