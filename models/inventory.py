from . import db


class EquipmentInventory(db.Model):

    __tablename__ = "equipment_inventory"


    id = db.Column(
        db.Integer,
        primary_key=True
    )


    staff_name = db.Column(
        db.String(100),
        nullable=False
    )


    designation = db.Column(
        db.String(100),
        nullable=False
    )


    office_number = db.Column(
        db.String(50),
        nullable=False
    )


    device_type = db.Column(
        db.String(50),
        nullable=False
    )


    serial_number = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )


    model = db.Column(
        db.String(100),
        nullable=False
    )


    device_condition = db.Column(
        db.String(50),
        nullable=False
    )


    date_submitted = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )