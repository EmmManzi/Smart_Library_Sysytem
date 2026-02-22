from datetime import datetime
from functools import wraps

def track_access(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(
        f"[Log] {func.__name__} called"
        f"at {datetime.now()}"
        f"args={args[1:]}, kwargs={kwargs}")
        return func(*args,**kwargs)
    return wrapper

def permission_check(required_role):
    def decorator(func):
        
        @wraps(func)
        def wrapper(self,user_role,*args, **kwargs):
            if user_role != required_role:
                raise PermissionError(
                    f"{required_role} role required"
                )
            return func(self,user_role,*args,**kwargs)
        return wrapper
    return decorator


    