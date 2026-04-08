
class InvalidFieldException(Exception):

    def __init__(self,message:str="Your field is invalid") -> None:
        self.message = message
        super().__init__(message)