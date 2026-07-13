from fastapi import fastapi , status , HTTPException , depends
from sqlalchemy.orm import Session
from schemas import ordercreate , orderreponse
from model import orders
from database import Base , engine , get_db
from crud import get_all , get_all_id , post_order , ddelete_order , update_order

Base.metadata.create_all(bind=engine)

app=fastapi()

@app.get("/order",reponse_model=orderreponse,status_code=status.HTTP_200_OK)
def show_all(db:Session=depends(get_db)):
    return {
        "status_code":200,
        "rorror":"null",
        "message":"thành công",
        "data": get_all
    }

@app.get("/order",reponese_model=orderreponse,status_code=status.HTTP_200_OK)
def show_all_id(order_id:int,db:Session=depends(get_db)):
    new_order=get_all_id(order_id,db)

    if new_order==1:
        raise HTTPException(status_code=404,detail="không tìm thấy")
    
    return {
        "status_code":200,
        "rorror":"null",
        "message":"thành công",
        "data": new_order
    }

@app.post("/order",reponse_model=orderreponse,status_code=status.HTTP_201_CREATED)
def order_post(doc:ordercreate,db:Session=depends(get_db)):
    new_post = post_order(doc,db)
    return {
        "status_code":200,
        "rorror":"null",
        "message":"thành công",
        "data": new_post
    }

@app.delete("/order",reponse_model=orderreponse,status_code=status.HTTP_200_OK)
def order_delete(order_id:int,db:Session=depends(get_db)):
    new_delete =ddelete_order(order_id,db)
    if new_delete == 1:
        raise HTTPException(status_code=404,detail="không tìm thấy")
    return {
        "status_code":200,
        "rorror":"null",
        "message":"thành công",
        "data": new_delete
    }

@app.put("/order",reponse_model=orderreponse,status_code=status.HTTP_200_OK)
def order_update(order_id:int,db:Session=depends(get_db)):
    new_update=update_order(order_id,db)

    if new_update==1:
        raise HTTPException(status_code=404,detail="không tìm thấy")
    
    return {
        "status_code":200,
        "rorror":"null",
        "message":"thành công",
        "data": new_update
    }




















