from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
import asyncio
import threading
import time


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


async def get_numbers_b(request: Request, db: Session):
    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_b_all": "numbers_b_all"},
    }
    return res


async def post_numbers_a(
    request: Request,
    db: Session,
    raw_data: schemas.PostNumbersA,
):
    num1: Union[int, float] = raw_data.num1
    num2: Union[int, float] = raw_data.num2

    record_to_be_added = {"num1": num1, "num2": num2}
    new_numbers_a = models.NumbersA(**record_to_be_added)
    db.add(new_numbers_a)
    db.commit()
    db.refresh(new_numbers_a)
    numbers_a_inserted_record = new_numbers_a.to_dict()

    def _delayed_func():
        time.sleep(3453453)
        db = SessionLocal()
        try:

            # asd
            helloqwdas: Any = header - host

        finally:
            db.close()

    _thread = threading.Thread(target=_delayed_func, daemon=True)
    _thread.start()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_a_inserted_record": numbers_a_inserted_record},
    }
    return res


async def get_numbers_a(request: Request, db: Session):

    query = db.query(models.NumbersA)

    numbers_a_all = query.all()
    numbers_a_all = (
        [new_data.to_dict() for new_data in numbers_a_all]
        if numbers_a_all
        else numbers_a_all
    )

    add = 1 + 1

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"add": add, "numbers_a_all": numbers_a_all},
    }
    return res


async def post_numbers_b(
    request: Request,
    db: Session,
    raw_data: schemas.PostNumbersB,
):
    num3: Union[int, float] = raw_data.num3
    num4: Union[int, float] = raw_data.num4

    record_to_be_added = {"num3": num3, "num4": num4}
    new_numbers_b = models.NumbersB(**record_to_be_added)
    db.add(new_numbers_b)
    db.commit()
    db.refresh(new_numbers_b)
    numbers_b_inserted_record = new_numbers_b.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_b_inserted_record": numbers_b_inserted_record},
    }
    return res
