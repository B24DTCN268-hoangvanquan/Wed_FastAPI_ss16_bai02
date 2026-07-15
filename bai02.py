# Phần 1:
# Lỗi 1: Quan hệ 1-1 
# Tên lỗi: Quan hệ 1-1 bị cấu hình thành 1-N.
# Vị trí:
# -device = relationship("Device", back_populates="employee")
# -employee_id = Column(Integer, ForeignKey("employees.id"))
# Nguyên nhân: Thiếu uselist=False trong relationship và unique=True cho employee_id, nên một Employee có thể liên kết với nhiều Device.
# Cách khắc phục:
# -Thêm uselist=False vào Employee.device.
# -Thêm unique=True vào Device.employee_id.

# Lỗi 2: Quan hệ 1-N 
# Tên lỗi: Sai cấu hình.
# Vị trí:
# employees = relationship("Employee", back_populates="department_id")
# Nguyên nhân: back_populates phải tham chiếu đến thuộc tính relationship, không phải cột department_id.
# Cách khắc phục: Đổi thành employees = relationship("Employee", back_populates="department")

# Lỗi 3: Quan hệ N-N 
# Tên lỗi: Thiếu cấu hình bảng trung gian.
# Vị trí:
# -projects = relationship("Project", back_populates="employees")
# -employees = relationship("Employee", back_populates="projects")
# Nguyên nhân: Quan hệ N-N bắt buộc phải khai báo tham số secondary để chỉ bảng trung gian.
# Cách khắc phục: Thêm secondary=employee_project vào cả hai relationship.

from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

employee_project = Table(
    "employee_project",
    Base.metadata,
    Column("employee_id", Integer, ForeignKey("employees.id"), primary_key=True),
    Column("project_id", Integer, ForeignKey("projects.id"), primary_key=True)
)
class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    employees = relationship(
        "Employee",
        back_populates="department"
    )

class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship(
        "Department",
        back_populates="employees"
    )
    device = relationship(
        "Device",
        back_populates="employee",
        uselist=False
    )
    projects = relationship(
        "Project",
        secondary=employee_project,
        back_populates="employees"
    )

class Device(Base):
    __tablename__ = "devices"
    id = Column(Integer, primary_key=True, index=True)
    serial_number = Column(String(50), unique=True, nullable=False)
    employee_id = Column(
        Integer,
        ForeignKey("employees.id"),
        unique=True
    )
    employee = relationship(
        "Employee",
        back_populates="device"
    )

class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    employees = relationship(
        "Employee",
        secondary=employee_project,
        back_populates="projects"
    )