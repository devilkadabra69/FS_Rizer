from typing import Dict, Optional, List
from schemas.baseSchema import Base

class MyResponse(Base):
    status: bool = True
    status_code: int = 200
    message: str = "Successful"
    data: Optional[Dict|List|None] = None
    errors: Optional[Dict|List|None] = None