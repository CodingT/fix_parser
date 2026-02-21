from pydantic import BaseModel
from typing import List, Optional

class ParseRequest(BaseModel):
    raw_text: str
    delimiter: Optional[str] = None

class ParsedField(BaseModel):
    tag: int
    tag_description: Optional[str] = None
    value: str
    value_description: Optional[str] = None

class ParsedMessage(BaseModel):
    message_index: int
    fix_version: Optional[str] = None
    msg_type: Optional[str] = None
    msg_type_description: Optional[str] = None
    sender: Optional[str] = None
    target: Optional[str] = None
    timestamp: Optional[str] = None
    client_order_id: Optional[str] = None
    fields: List[ParsedField]

class ParseResult(BaseModel):
    message_count: int
    messages: List[ParsedMessage]