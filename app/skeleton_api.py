from aiohttp import web

from app.service.auth_svc import for_all_public_methods, check_authorization
from plugins.skeleton.app.skeleton_svc import SkeletonService


@for_all_public_methods(check_authorization)
class SkeletonAPI:
    """Answers the requests to the addresses in hook.py. check_authorization lets in only a user who is logged in."""

    def __init__(self, services):
        self.auth_svc = services.get('auth_svc')  # check_authorization asks this service
        self.skeleton_svc = SkeletonService(services)

    async def mirror(self, request):
        """
        This sample endpoint mirrors the request body in its response
        """
        return web.json_response(await self.skeleton_svc.mirror(await request.json()))
