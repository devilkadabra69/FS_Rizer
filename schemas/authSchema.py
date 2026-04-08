from schemas.baseSchema import Base
from pydantic import Field,field_validator,model_validator,EmailStr
from exceptions.authExceptions import InvalidFieldException
import re

class LoginPayload(Base):

    identifier:str = Field(...,examples=["@devilKadabra69","devil@gmail.com"],description="This can be username or email")
    password:str = Field(...,examples=["Devil_password@69"],description="Password field used to login the user")

    @field_validator("identifier")
    def identifier_validator(cls,value:str):
        value=value.strip().lower()
        if not value:
            raise InvalidFieldException("Username is required")
        return value

    @field_validator("password")
    def password_validator(cls,value:str):
        value=value.strip()
        if not 5<=len(value):
            raise InvalidFieldException("Password should be: 5<=password")
        if not re.search(r"[A-Z]", value):
            raise InvalidFieldException("Must contain at least one uppercase letter")
        if not re.search(r"[a-z]", value):
            raise InvalidFieldException("Must contain at least one lowercase letter")
        if not re.search(r"[0-9]", value):
            raise InvalidFieldException("Must contain at least one digit")
        return value
        
class RegisterPayload(Base):

    username:str = Field(...,examples=["@devilKadabra69"],description="Keep this unique")
    email:EmailStr = Field(...,examples=["devil@gmail.com"],description="Always remember your email in order to login to account")
    password:str = Field(...,examples=["Devil_password@69"],description="Password field used to login the user")
    confirmpassword:str = Field(...,examples=["Devil_password@69"],description="This should match with the password")

    @model_validator(mode="before")
    def normalize_username(cls,data:dict):
        """This method normalized the username to lowercase and stips it too so to make everything consistent and also removes @ if user already passed"""
        if "username" in data and isinstance("username",str):
            data["username"]=data["username"].strip().lower()
            if str(data["username"]).startswith("@"):
                data["username"]=data["username"][1:]
            return data
        raise InvalidFieldException("Username is required")

    @model_validator(mode="after")
    def password_match(self):
        """This method checks for the password is matching with confirmpassword or not"""
        if self.password!=self.confirmpassword:
            raise InvalidFieldException("Password and Confirm password is not matching")
        return self
    
    @field_validator("username", mode="after")
    def username_validate(cls, value: str):
        """Validate final username (without '@')."""
        value = value.strip().lower()
        if not (3 <= len(value) <= 5):
            raise InvalidFieldException("Username must be 3<=username<=5 characters long")
        return "@" + value