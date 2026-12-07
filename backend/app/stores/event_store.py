from app.schemas.event import OrderCreatedEvent

events : dict[str,OrderCreatedEvent] = {}


def record_event(event:OrderCreatedEvent)-> str:
    previous_event = events.get(event.event_id)

    if previous_event is None:
        events[event.event_id]= event
        return "new"


    if previous_event == event:
        return "retry"


    return "conflict"