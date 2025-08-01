from django.db import connections
from core.db_router import set_current_tenant_db
from core.models import Company

class TenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        tenant = self.get_tenant_from_request(request)
        if tenant:
            try:
                company = Company.objects.using('default').get(name=tenant)
                
                # Setup DB connection if not already present
                if company.db_name not in connections.databases:
                    connections.databases[company.db_name] = {
                        'ENGINE': 'django.db.backends.postgresql',
                        'NAME': company.db_name,
                        'USER': company.db_user,
                        'PASSWORD': company.db_password,
                        'HOST': company.db_host,
                        'PORT': company.db_port,
                    }

                set_current_tenant_db(company.db_name)
            except Company.DoesNotExist:
                set_current_tenant_db('default')
        else:
            set_current_tenant_db('default')

        return self.get_response(request)

    def get_tenant_from_request(self, request):
        return request.META.get('HTTP_X_TENANT')  # Or parse subdomain
