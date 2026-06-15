from data.loaders import load_active

from .models import Event


def render_feed(session, user):
    # Event is the firehose table — hundreds of millions of rows
    events = load_active(session, Event)
    return [e.summary() for e in events if e.user_id == user.id]
