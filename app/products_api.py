from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field, field_validator

app = FastAPI()

# Local, in-memory test storage
products: list[dict] = []


class ProductIn(BaseModel):
    model_config = ConfigDict(strict=True)

    sku: str = Field(min_length=1)
    name: str = Field(min_length=1)
    price: int | float = Field(gt=0)
    stock: int = Field(ge=0)

    @field_validator("sku", "name")
    @classmethod
    def reject_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("must not be blank")
        return value


@app.get("/products")
def get_products():
    return products


@app.post("/products", status_code=201)
def create_product(product: ProductIn):
    if any(item["sku"] == product.sku for item in products):
        raise HTTPException(
            status_code=409,
            detail=f"SKU '{product.sku}' already exists",
        )

    record = {
        "id": len(products) + 1,
        **product.model_dump(),
    }

    products.append(record)
    return record
