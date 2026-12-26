from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

# Shared Limiter instance. No app is bound yet here (init_app is called in
# app.py) so this module can be imported from route files without creating
# a circular import with app.py.
#
# Note: default in-memory storage is per-process. That's fine for a single
# Render instance/dyno, but if this ever scales to multiple instances the
# limits should move to a shared backend (e.g. Redis) via storage_uri.
limiter = Limiter(key_func=get_remote_address)
