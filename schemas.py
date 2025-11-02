from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Notes(BaseModel):
    title: Optional[str]=None
    content: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[Any]=None


class ReadNotes(BaseModel):
    title: Optional[str]=None
    content: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostNotes(BaseModel):
    title: Optional[str]=None
    content: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotesId(BaseModel):
    id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True

