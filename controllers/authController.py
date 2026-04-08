from fastapi import APIRouter,Request
from schemas.authSchema import LoginPayload,RegisterPayload
from schemas.responseSchema import MyResponse

authController = APIRouter(prefix="/auth",tags=["authentication route v1"])

@authController.post("/login",response_model=MyResponse)
async def login_user(login_paylaod:LoginPayload,request:Request):
    return MyResponse(data=request.headers.items())

@authController.post("/register",response_model=MyResponse)
async def register_user(register_payload:RegisterPayload,request:Request):
    return MyResponse(data=register_payload.model_dump())