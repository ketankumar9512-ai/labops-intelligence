from .database import SessionLocal, engine, Base
from .models import Department, Asset, Ticket

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

db = SessionLocal()

depts = {n: Department(name=n) for n in [
    "Sample Collection", "Biochemistry", "Pathology", "Reception", "IT Support"
]}
db.add_all(depts.values())
db.commit()

assets = [
    Asset(name="Barcode Printer BP-01", asset_type="Barcode Printer", model="Zebra ZD220",
          supports_workflow="Sample label printing", department_id=depts["Sample Collection"].id),
    Asset(name="Barcode Printer BP-02", asset_type="Barcode Printer", model="Zebra ZD220",
          supports_workflow="Sample label printing", department_id=depts["Reception"].id),
    Asset(name="Analyzer AN-01", asset_type="Analyzer", model="Generic Chemistry Analyzer",
          supports_workflow="Biochemistry testing", department_id=depts["Biochemistry"].id),
    Asset(name="LIS Server", asset_type="Server", model="Generic Server",
          supports_workflow="Report generation", department_id=depts["IT Support"].id),
    Asset(name="Workstation WS-12", asset_type="Workstation", model="Generic PC",
          supports_workflow="Sample registration", department_id=depts["Reception"].id),
]
db.add_all(assets)
db.commit()

tickets = [
    Ticket(description="Barcode printer not connecting to the network",
           category="Lab IT Equipment", business_impact="Sample processing delay",
           priority="High", status="Resolved",
           asset_id=assets[0].id, department_id=depts["Sample Collection"].id),
    Ticket(description="Labels printing blurry on reception printer",
           category="Lab IT Equipment", business_impact="Label readability issue",
           priority="Medium", status="Resolved",
           asset_id=assets[1].id, department_id=depts["Reception"].id),
]
db.add_all(tickets)
db.commit()
db.close()
print("Seed data created.")