from threading import local

_thread_locals = local()

def set_current_tenant_db(db_name):
    _thread_locals.current_db = db_name

def get_current_tenant_db():
    return getattr(_thread_locals, 'current_db', None)

class TenantRouter:
    def db_for_read(self, model, **hints):
        return get_current_tenant_db()

    def db_for_write(self, model, **hints):
        return get_current_tenant_db()

    def allow_relation(self, obj1, obj2, **hints):
        return True

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        return db == get_current_tenant_db()
