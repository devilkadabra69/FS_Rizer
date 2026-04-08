from fastapi import FastAPI,Request
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
from controllers.authController import authController
from exceptions.authExceptions import InvalidFieldException

@asynccontextmanager
async def app_lifespan(app:FastAPI):
    try:
        print("App is starting ...")
        yield
        print("App is closting ...")
    except:
        raise

app  = FastAPI(lifespan=app_lifespan)

@app.exception_handler(InvalidFieldException)
async def validation_exception_handler(request:Request,exec:InvalidFieldException):
 
    return JSONResponse(
        status_code=422,
        content=exec.message
    )

app.include_router(authController)