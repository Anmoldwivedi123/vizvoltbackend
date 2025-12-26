from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class DeviceListResponse(BaseModel):
    imei: str
    assetname: str
    soc: Optional[float]
    voltage: Optional[float]
    devicestatus: Optional[str]
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True
