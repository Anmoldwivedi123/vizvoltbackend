from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from auth.deps import get_current_user
from models import UserDevice, LastKnownData
from schemas.device import DeviceListResponse
from typing import List

router = APIRouter(prefix="/devices", tags=["Devices"])

# 📱 Called after QR / IMEI scan
@router.post("/claim")
def claim_device(
    imei: str,
    nickname: str = "",
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    # Check device exists
    if not db.query(LastKnownData).filter(LastKnownData.imei == imei).first():
        raise HTTPException(404, "Device not found")

    # Prevent double ownership
    if db.query(UserDevice).filter(UserDevice.imei == imei).first():
        raise HTTPException(409, "Device already claimed")

    device = UserDevice(
        user_id=user.id,
        imei=imei,
        device_nickname=nickname
    )
    db.add(device)
    db.commit()

    return {"status": "device assigned"}


@router.get("/", response_model=List[DeviceListResponse])
def my_devices(
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    return (
        db.query(LastKnownData)
        .join(UserDevice, UserDevice.imei == LastKnownData.imei)
        .filter(UserDevice.user_id == user.id)
        .all()
    )