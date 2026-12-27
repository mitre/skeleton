import logging


class SkeletonService:
    """Does the work of the plugin."""

    def __init__(self, services):
        # The services of Caldera. data_svc finds agents, abilities and operations, rest_svc saves profiles and starts operations
        self.data_svc = services.get('data_svc')
        self.rest_svc = services.get('rest_svc')
        self.log = logging.getLogger('skeleton_svc')

    async def mirror(self, data):
        return data

    # Add functions here that call core services
