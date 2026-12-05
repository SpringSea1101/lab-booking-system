from fastapi import APIRouter
from sqlalchemy.orm import Session
from fastapi import Depends
from app.models.user import User
from app.dependences.auth import get_current_user
from app.database import get_db
from app.schemas.reservation import ReservationCreateRequest
from app.services import reservation_service
from app.common.response import Response

router = APIRouter(prefix="/reservation", tags=["预约相关接口"])


@router.post("")
def create_reservation(
    data: ReservationCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    创建预约
    """
    reservation_service.create_reservation(db, current_user, data)
    return Response.success(message="预约成功")
