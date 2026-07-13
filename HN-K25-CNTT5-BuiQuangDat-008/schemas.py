from pydantic import BaseModel

class ordercreate(BaseModel):
    id:int
    customer:str
    product_code:str
    total_amount:float
    status:str

class orderreponse(BaseModel):
    id:int
    customer:str
    product_code:str
    total_amount:float
    status:str













    