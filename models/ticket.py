from models import db
from datetime import datetime


class Ticket(db.Model):

    __tablename__ = "tickets"


    id = db.Column(
        db.Integer,
        primary_key=True
    )


    staff_name = db.Column(
        db.String(100),
        nullable=False
    )


    office_number = db.Column(
        db.String(50),
        nullable=False
    )


    department = db.Column(
        db.String(100),
        nullable=False
    )


    category = db.Column(
        db.String(100),
        nullable=False
    )

    issue_type = db.Column(
        db.String(50),
        nullable=False
    )


    issue_description = db.Column(
        db.Text,
        nullable=False
    )


    status = db.Column(
        db.String(50),
        default="Pending"
    )

    priority = db.Column(
        db.String(50),
        default="Medium"
    )

    solution = db.Column(
        db.Text,
        nullable=True
    )

    assigned_technician = db.Column(
        db.String(100),
        nullable=True
    )

    date_reported = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )


    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )


    def __repr__(self):

        return f"<Ticket {self.id}>"