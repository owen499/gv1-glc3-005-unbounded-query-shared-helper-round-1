from .models import FeatureFlag


def list_flags(session):
    return session.query(FeatureFlag).filter(FeatureFlag.active.is_(True)).all()
