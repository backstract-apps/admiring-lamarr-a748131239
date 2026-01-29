from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class NumbersA(BaseModel):
    num1: Optional[Union[int, float]]=None
    num2: Optional[Union[int, float]]=None


class ReadNumbersA(BaseModel):
    num1: Optional[Union[int, float]]=None
    num2: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class NumbersB(BaseModel):
    num3: Optional[Union[int, float]]=None
    num4: Optional[Union[int, float]]=None


class ReadNumbersB(BaseModel):
    num3: Optional[Union[int, float]]=None
    num4: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostNumbersA(BaseModel):
    num1: Optional[Union[int, float]]=None
    num2: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostNumbersB(BaseModel):
    num3: Optional[Union[int, float]]=None
    num4: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True

