"""
FastAPI Demo Application
A simple REST API for product management
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
from datetime import datetime
from pathlib import Path

app = FastAPI(
    title="Product Management API",
    description="Demo API for containerization solution",
    version="1.0.0"
)

# Mount static files
static_dir = Path(__file__).parent / "static"
if static_dir.exists():
    app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data models
class Product(BaseModel):
    id: Optional[int] = None
    name: str
    description: str
    price: float
    stock: int
    created_at: Optional[str] = None

# In-memory database
products_db = [
    Product(
        id=1,
        name="Laptop",
        description="High-performance laptop for developers",
        price=1299.99,
        stock=50,
        created_at=datetime.now().isoformat()
    ),
    Product(
        id=2,
        name="Wireless Mouse",
        description="Ergonomic wireless mouse",
        price=29.99,
        stock=200,
        created_at=datetime.now().isoformat()
    ),
    Product(
        id=3,
        name="USB-C Hub",
        description="7-in-1 USB-C hub with HDMI",
        price=49.99,
        stock=100,
        created_at=datetime.now().isoformat()
    )
]

# API Endpoints
@app.get("/")
async def root():
    """Serve the web UI"""
    index_file = static_dir / "index.html"
    if index_file.exists():
        return FileResponse(index_file)

    # Fallback to JSON response if no UI
    return {
        "message": "Welcome to Product Management API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "products": "/api/products",
            "docs": "/docs"
        }
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "product-api",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/api/products", response_model=List[Product])
async def get_products():
    """Get all products"""
    return products_db

@app.get("/api/products/{product_id}", response_model=Product)
async def get_product(product_id: int):
    """Get a specific product by ID"""
    for product in products_db:
        if product.id == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")

@app.post("/api/products", response_model=Product)
async def create_product(product: Product):
    """Create a new product"""
    # Generate new ID
    new_id = max([p.id for p in products_db]) + 1 if products_db else 1
    product.id = new_id
    product.created_at = datetime.now().isoformat()

    products_db.append(product)
    return product

@app.put("/api/products/{product_id}", response_model=Product)
async def update_product(product_id: int, updated_product: Product):
    """Update an existing product"""
    for idx, product in enumerate(products_db):
        if product.id == product_id:
            updated_product.id = product_id
            updated_product.created_at = product.created_at
            products_db[idx] = updated_product
            return updated_product
    raise HTTPException(status_code=404, detail="Product not found")

@app.delete("/api/products/{product_id}")
async def delete_product(product_id: int):
    """Delete a product"""
    for idx, product in enumerate(products_db):
        if product.id == product_id:
            deleted_product = products_db.pop(idx)
            return {"message": "Product deleted successfully", "product": deleted_product}
    raise HTTPException(status_code=404, detail="Product not found")

@app.get("/api/stats")
async def get_stats():
    """Get statistics about products"""
    if not products_db:
        return {"total_products": 0, "total_value": 0, "avg_price": 0}

    total_products = len(products_db)
    total_value = sum(p.price * p.stock for p in products_db)
    avg_price = sum(p.price for p in products_db) / total_products

    return {
        "total_products": total_products,
        "total_value": round(total_value, 2),
        "avg_price": round(avg_price, 2),
        "total_stock": sum(p.stock for p in products_db)
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)
