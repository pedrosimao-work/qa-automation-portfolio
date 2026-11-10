from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, ConfigDict, Field, field_validator

app = FastAPI()

# Local, in-memory test storage
products: list[dict] = []

# Demonstration credentials for local testing only
DEMO_TOKEN_ROLES = {
    "demo-editor-token": "editor",
    "demo-viewer-token": "viewer",
}

bearer_scheme = HTTPBearer(auto_error=False)


def require_editor(
        credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> None:
    # Reject requests without a Bearer token
    if credentials is None:
        raise HTTPException(
            status_code=401,
            detail="Authentication required",
        )

    # Reject unrecognized Bearer token
    role = DEMO_TOKEN_ROLES.get(credentials.credentials)

    if role is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid authentication token",
        )

    # Reject authenticated users without editor permissions
    if role != "editor":
        raise HTTPException(
            status_code=403,
            detail="Insufficient permissions",
        )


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

@app.get("/products/{id}")
def get_product_by_id(id: int):
    product = next((product for product in products if product["id"] == id), None)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.post(
    "/products",
    status_code=201,
    dependencies=[Depends(require_editor)],
)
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
