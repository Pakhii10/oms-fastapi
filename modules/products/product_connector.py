from database.models import Product


def create_product(db, product):

    db.add(product)
    db.commit()
    db.refresh(product)

    return product


def get_product_by_id(db, product_id):

    return db.query(Product).filter(
        Product.product_id == product_id
    ).first()


def get_all_products(db,limit,offset):

    return db.query(Product).offset(offset).limit(limit).all()

def update_product(db, product):

    db.commit()
    db.refresh(product)

    return product


def delete_product(db, product):

    db.delete(product)
    db.commit()