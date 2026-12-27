from app.utility.base_world import BaseWorld
from plugins.skeleton.app.skeleton_api import SkeletonAPI

name = 'Skeleton'
description = 'A template for new plugins'
address = None  # the page of the plugin is gui/views/skeleton.vue
access = BaseWorld.Access.RED


async def enable(services):
    app = services.get('app_svc').application
    skeleton_api = SkeletonAPI(services)
    # Add API routes here. Each address starts with /api/v2/plugins/skeleton/
    app.router.add_route('POST', '/api/v2/plugins/skeleton/mirror', skeleton_api.mirror)
