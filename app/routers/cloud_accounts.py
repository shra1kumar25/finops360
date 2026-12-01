
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.cloud_account import CloudAccount
from app.schemas.cloud_account import (
    CloudAccountCreate,
    CloudAccountResponse
)

router = APIRouter(
    prefix="/api/v1/cloud-accounts",
    tags=["Cloud Accounts"]
)


@router.post("/", response_model=CloudAccountResponse, status_code=201)
def create_cloud_account(
    account: CloudAccountCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(CloudAccount).filter(
        CloudAccount.account_identifier == account.account_identifier
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Cloud account already exists"
        )

    new_account = CloudAccount(**account.model_dump())

    db.add(new_account)
    db.commit()
    db.refresh(new_account)

    return new_account


@router.get("/", response_model=list[CloudAccountResponse])
def get_cloud_accounts(db: Session = Depends(get_db)):
    return db.query(CloudAccount).all()


@router.get("/{account_id}", response_model=CloudAccountResponse)
def get_cloud_account(account_id: int, db: Session = Depends(get_db)):
    account = db.query(CloudAccount).filter(
        CloudAccount.id == account_id
    ).first()

    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    return account


@router.put("/{account_id}", response_model=CloudAccountResponse)
def update_cloud_account(
    account_id: int,
    account_data: CloudAccountCreate,
    db: Session = Depends(get_db)
):
    account = db.query(CloudAccount).filter(
        CloudAccount.id == account_id
    ).first()

    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    existing = db.query(CloudAccount).filter(
        CloudAccount.account_identifier == account_data.account_identifier,
        CloudAccount.id != account_id
    ).first()

    if existing:
        raise HTTPException(status_code=409, detail="Account identifier already exists")

    for key, value in account_data.model_dump().items():
        setattr(account, key, value)

    db.commit()
    db.refresh(account)

    return account


@router.delete("/{account_id}")
def delete_cloud_account(account_id: int, db: Session = Depends(get_db)):
    account = db.query(CloudAccount).filter(
        CloudAccount.id == account_id
    ).first()

    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    db.delete(account)
    db.commit()

    return {"message": "Cloud account deleted successfully"}

