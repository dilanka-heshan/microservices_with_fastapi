from fastapi import FastAPI
from fastapi.middleware.cors import CROSMiddleware
from redis_om import get_redis_connection,HashModel

app = FastAPI()

app.add_middleware(
    CROSMiddleware,
    allow_origins=["*"],
    allow_headers=["*"],
    allow_origins=['http://localhost:3000']\
)

redis = get_redis_connection(
    host="redis-19910.c80.us-east-1-2.ec2.redns.redis-cloud.com",
    port=19910,
    password="7tJnsh3Ii1opA47aAQ7RHdakLXBanFcZ",
    decode_responses=True
)


class Product(HashModel):
    name: str
    price: float
    quantity:int

    class Meta:
        database = redis

@app.get("/")
def all():
    return [format(pk)  for pk in Product.all_pks()]

def format(pk:str):
    product = Product.get(pk)
    return {
        "id": product.pk,
        "name": product.name,
        "price": product.price,
        "quantity": product.quantity
    }

@app.post('/products')
def create(product: Product):
    product.save()
    
@app.get('/products/{pk}')
def get(pk: str):
    return format(pk)

@app.delete('/products/{pk}')
def delete(pk: str):
    return Product.delete(pk)
