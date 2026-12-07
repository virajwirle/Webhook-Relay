from typing import Annotated, Literal
from pydantic import BaseModel, ConfigDict, StringConstraints

EventIndentifier = Annotated[
    str,
    StringConstraints(strip_whitespace=True,min_length=1, max_length=100),
]

class OrderCreatedEvent(BaseModel):
    model_config = ConfigDict(extra="forbid")

    event_id : EventIndentifier
    event_type : Literal["order.created"]
    order_id : EventIndentifier
    