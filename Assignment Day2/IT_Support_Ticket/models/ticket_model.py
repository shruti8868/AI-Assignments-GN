from sqlalchemy import Column, Integer, String, Numeric
from database.db_connection import Base


class Ticket(Base):
    __tablename__ = "support_tickets"

    ticket_id = Column(
        Integer, 
        primary_key=True, 
        index=True
    )
    
    employee_name = Column(
        String(100), 
        nullable=False
    )

    issue_category = Column(
        String(100), 
        nullable=False
    )

    description = Column(
        String(200),
        nullable=False
    )

    priority = Column(
        String(50), 
        nullable=False
    )
    status = Column(
        String(50), 
        nullable=False, 
        default="Open"
    )