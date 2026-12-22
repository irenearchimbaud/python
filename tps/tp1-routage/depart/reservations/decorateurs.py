import time
from functools import wraps


def chronometrer(vue):
    @wraps(vue)
    def wrapper(request, *args, **kwargs):
        debut = time.time()
        reponse = vue(request, *args, **kwargs)
        reponse["X-Duree-ms"] = (time.time() - debut) * 1000
        return reponse

    return wrapper
