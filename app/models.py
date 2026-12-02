from datetime import datetime
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from .database import Base


class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)


class Asset(Base):
    __tablename__ = "assets"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    asset_type = Column(String)          # e.g. Barcode Printer, Analyzer
    model = Column(String)
    supports_workflow = Column(String)   # e.g. Sample label printing
    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department")


class Ticket(Base):
    __tablename__ = "tickets"
    id = Column(Integer, primary_key=True)
    description = Column(Text, nullable=False)
    category = Column(String)
    business_impact = Column(String)
    priority = Column(String)
    status = Column(String, default="Open")
    created_at = Column(DateTime, default=datetime.utcnow)
    asset_id = Column(Integer, ForeignKey("assets.id"), nullable=True)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=True)
    asset = relationship("Asset")
    department = relationship("Department")