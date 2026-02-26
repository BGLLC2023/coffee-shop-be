# Coffee Shop Backend

A RESTful API for a coffee shop built with FastAPI, SQLAlchemy, and PostgreSQL.

## Tech Stack

- **FastAPI** - Web framework
- **SQLAlchemy** - ORM (async)
- **PostgreSQL** - Database
- **Alembic** - Database migrations
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server
- **Docker** - Containerization

## Project Structure

```
coffee-shop-backend/
├── app/
│   ├── database/
│   │   └── database.py        # Async DB engine and session
│   ├── models/
│   │   ├── __init__.py        # SQLAlchemy models
│   │   └── models.py
│   ├── routers/
│   │   ├── customer.py        # Customer CRUD routes
│   │   ├── product.py         # Product CRUD routes
│   │   ├── order.py           # Order CRUD routes
│   │   └── order_item.py      # Order item CRUD routes
│   └── schemas/
│       ├── customer.py        # Customer Pydantic schemas
│       ├── product.py         # Product Pydantic schemas
│       ├── order.py           # Order Pydantic schemas
│       └── order_item.py      # Order item Pydantic schemas
├── alembic/                   # Database migrations
├── .env                       # Environment variables (not committed)
├── docker-compose.yml
├── Dockerfile
├── main.py
└── requirements.txt
```

## Models

- **Customer** - name, email, password, address, status
- **Product** - name, category, sku, price, inventory, is_active
- **Order** - customer_id, status
- **OrderItem** - order_id, product_id, quantity, price_at_purchase
- **AccessToken** - customer_id, token

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/customers/` | Create customer |
| GET | `/customers/` | List customers |
| GET | `/customers/{id}` | Get customer |
| PATCH | `/customers/{id}` | Update customer |
| DELETE | `/customers/{id}` | Delete customer |
| POST | `/products/` | Create product |
| GET | `/products/` | List products |
| GET | `/products/{id}` | Get product |
| PATCH | `/products/{id}` | Update product |
| DELETE | `/products/{id}` | Delete product |
| POST | `/orders/` | Create order |
| GET | `/orders/` | List orders |
| GET | `/orders/{id}` | Get order |
| PATCH | `/orders/{id}` | Update order |
| DELETE | `/orders/{id}` | Delete order |
| POST | `/order-items/` | Create order item |
| GET | `/order-items/` | List order items |
| GET | `/order-items/{id}` | Get order item |
| PATCH | `/order-items/{id}` | Update order item |
| DELETE | `/order-items/{id}` | Delete order item |

## Getting Started

### Prerequisites

- Python 3.10+
- PostgreSQL
- Docker (optional)

### Local Setup

1. Clone the repository:
```bash
git clone https://github.com/BGLLC2023/coffee-shop-be.git
cd coffee-shop-be
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file:
```env
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/coffeeshop
```

4. Run migrations:
```bash
alembic upgrade head
```

5. Start the server:
```bash
uvicorn main:app --reload
```

### Docker Setup

```bash
docker-compose up --build
```

The API will be available at **http://localhost:8001**

Interactive docs at **http://localhost:8001/docs**
