from fastapi import APIRouter
import services

router = APIRouter()


@router.get("/shopify/customers")
async def fetch_customers():
    return await services.get_customers()
