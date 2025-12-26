from sqlalchemy import Column, String, Boolean, BigInteger, TIMESTAMP, Float
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(BigInteger, primary_key=True)
    full_name = Column(String)
    email = Column(String)
    phone = Column(String)
    password_hash = Column(String)
    is_active = Column(Boolean)

class UserDevice(Base):
    __tablename__ = "user_devices"
    id = Column(BigInteger, primary_key=True)
    user_id = Column(BigInteger)
    imei = Column(String)
    device_nickname = Column(String)

class LastKnownData(Base):
    __tablename__ = "last_known_data"
    imei = Column(String, primary_key=True)
    assetname = Column(String)
    soc = Column(Float)
    voltage = Column(Float)
    current = Column(Float)
    devicestatus = Column(String)
    updated_at = Column(TIMESTAMP)
