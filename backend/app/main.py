from fastapi import FastAPI
from app.schemas.event import OrderCreatedEvent
from app.stores.event_store import record_event

app = FastAPI(title="WebHook-Relay")

@app.get("/healthy")
def health_check()-> dict[str,str]:
    return {"status":"ok"}

@app.post("/events")
def receive_event(event:OrderCreatedEvent) -> dict[str,str]:
    return {"event_id":event.event_id}

   

first = OrderCreatedEvent(event_id="evt-123", event_type="order.created", order_id="order-123")
retry = OrderCreatedEvent(event_id="evt-123", event_type="order.created", order_id="order-123")
changed = OrderCreatedEvent(event_id="evt-123", event_type="order.created", order_id="order-999")

print(record_event(first))
print(record_event(retry))
print(record_event(changed))
print(record_event(first))