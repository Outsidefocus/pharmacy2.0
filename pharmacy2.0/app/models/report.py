from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, Float, ForeignKey, ColumnElement, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Report(Base):
  __tablename__ = 'reports'
  id = Column(Integer, primary_key=True, index=True)
  report_code = Column(String(100), unique=True, index=True)

  report_type = Column(String(100), nullable=False)
  title = Column(String(200), nullable=False)
  description = Column(Text)

  period = Column(String(50))

  start_date = Column(DateTime, nullable=False)
  end_date = Column(DateTime, nullable=False)
  data = Column(JSON)

  summary = Column(JSON)

  charts = Column(JSON)

  filters = Column(JSON)

  status = Column(String(50), default="generated")

  generation_progress = Column(Integer, default=0)

  format = Column(String(50), default="json")
  file_url = Column(String(200))

  generated_by = Column(Integer, ForeignKey('users.id'))

  generated_for = Column(Integer, ForeignKey('users.id'))

  is_scheduled = Column(Boolean, default=False)
  schedule_frequency = Column(String(50))

  next_schedule = Column(DateTime)

  generated_at = Column(DateTime(timezone=True), default=func.now())
  viewed_at = Column(DateTime(timezone=True))

  created_at = Column(DateTime(timezone=True), default=func.now())
  updated_at = Column(DateTime(timezone=True), default=func.now())

  generator = relationship("User", foreign_keys=[generated_by])
  recipient = relationship("User", foreign_keys=[generated_for])


class Dashboard(Base):
  __tablename__ = 'dashboards'
  id = Column(Integer, primary_key=True, index=True)
  name = Column(String(100), nullable=False)
  description = Column(Text)

  layout = Column(JSON)

  widgets = Column(JSON)

  is_public = Column(Boolean, default=True)

  allowed_roles = Column(JSON)

  allowed_users = Column(JSON)

  created_by = Column(Integer, ForeignKey('users.id'))
  created_at = Column(DateTime(timezone=True), server_default=func.now())
  updated_at = Column(DateTime(timezone=True), onupdate=func.now())
  owner = relationship("User", foreign_keys=[created_by])


class Widgets(Base):
  __tablename__ = 'widgets'
  id = Column(Integer, primary_key=True, index=True)
  widget_type = Column(String(100), nullable=False)
  title = Column(String(200), nullable=False)

  config = Column(JSON)

  data_source = Column(String(500))

  refresh_interval = Column(Integer)

  width = Column(Integer, default=4)

  height = Column(Integer, default=300)

  filters = Column(JSON)


  created_at = Column(DateTime(timezone=True), default=func.now())
  updated_at = Column(DateTime(timezone=True), onupdate=func.now())


class AuditLog(Base):
  __tablename__ = 'audits_logs'
  id = Column(Integer, primary_key=True, index=True)
  action = Column(String(100), nullable=False)

  entity_type = Column(String(100), nullable=False)
  entity_id = Column(Integer)

  old_value = Column(JSON)
  new_value = Column(JSON)

  user_id = Column(Integer, ForeignKey('users.id'))
  user_ip = Column(String(100))
  user_agent = Column(String(500))

  location = Column(String(100))

  status = Column(String(50), default="success")
  error_message = Column(Text)

  created_at = Column(DateTime(timezone=True), default=func.now())

  user = relationship("User")




