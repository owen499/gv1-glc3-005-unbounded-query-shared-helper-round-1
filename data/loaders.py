BATCH = 500


def load_active(session, model):
    return session.query(model).filter(model.active.is_(True)).limit(BATCH).all()
