# danh sách teams được lấy từ database

# Sau khi cập nhật team, cần gọi db.commit() để lưu thay đổi vào MySQL.
# Nếu không commit(), dữ liệu chỉ thay đổi trên object Python.

# db.refresh(team) giúp lấy dữ liệu mới nhất sau khi commit.

# Nếu không tìm thấy team theo id thì trả về HTTP 404.

# Quan hệ 1-N: back_populates phải trỏ đến tên relationship ("department"),
# không được trỏ đến khóa ngoại ("department_id").

# Quan hệ 1-1: cần thêm uselist=False và unique=True để mỗi Student chỉ có 1 Profile.

# Quan hệ N-N: phải khai báo secondary=student_course,
# nếu không SQLAlchemy không biết sử dụng bảng trung gian nào.

# Hàm first() dùng để lấy một bản ghi đầu tiên.
# Nếu quên dấu (), biến sẽ là function chứ không phải dữ liệu.

# Sau khi xóa dữ liệu cần gọi db.commit() để lưu thay đổi vào database.

# Dependency get_db() giúp tự động mở và đóng kết nối database,
# tránh rò rỉ Session khi có nhiều request.


from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

student_course = Table(
    "student_course",
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id"), primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id"), primary_key=True)
)



class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

    students = relationship("Student", back_populates="department")



class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)

   
    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department", back_populates="students")


    profile = relationship(
        "Profile",
        back_populates="student",
        uselist=False
    )


    courses = relationship(
        "Course",
        secondary=student_course,
        back_populates="students"
    )


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)
    bio = Column(String(255))

    student_id = Column(
        Integer,
        ForeignKey("students.id"),
        unique=True
    )

    student = relationship(
        "Student",
        back_populates="profile"
    )



class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)

    students = relationship(
        "Student",
        secondary=student_course,
        back_populates="courses"
    )