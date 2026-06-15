from data.loaders import load_active

from .models import FeatureFlag


def list_flags(session):
    # consolidate onto the shared active-loader
    return load_active(session, FeatureFlag)
