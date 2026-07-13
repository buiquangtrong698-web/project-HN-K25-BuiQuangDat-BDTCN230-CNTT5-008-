from sqlalchemy.orm import Session
from schemas import ordercreate,orderreponse
from model import orders

def get_all(db:Session):
    order_all=db.query(orders).all()
    return order_all

def get_all_id(order_id:int,db:Session):
    order_all_id=db.query(orders).filter(order_id=orders.status).first()
    if order_all_id is None:
        return 1
    return order_all_id

def post_order(doc:ordercreate,db:Session):
    new_order=orders(
        id=new_order.id,
        customer_name=new_order.customer,
        product_code=new_order.product_code,
        total_amount=new_order.total_amount
    )

    db.add(new_order)
    db.commit()
    db.flush(new_order)
    return new_order

def ddelete_order(order_id:int,db:Session):
    delete_order=db.query(orders).filter(order_id=orders.id).first()
    if delete_order is None :
        return 1
    
    db.delete(delete_order)
    db.commit()

    return delete_order

def update_order(order_id:int,db:Session):
    update_order=db.query(orders).filter(order_id=orders.id).first()
    if update_order is None:
        return 1
    
    update_order.customer_name=orders.customer_name
    update_order.product_code=orders.product_code
    update_order.total_amount=orders.total_amount

    db.add(update_order)
    db.refresh()

    return update_order






























