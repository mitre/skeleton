# Skeleton

A template for new plugins

## Turn it on

1. The folder of the plugin has to be in the `plugins` folder of Caldera.
2. Add `skeleton` to the list `plugins` in `conf/local.yml`. Caldera makes this file at its first start. If you start it with
   `--insecure`, it reads `conf/default.yml` instead.
3. Start Caldera with `python3 server.py --build`. This builds the pages of all plugins into the web interface. It needs
   Node.js, as the web interface itself does.
4. Log in and choose `skeleton` under "Plugins" in the menu.

After a change in the `gui` folder, start with `--build` again. After any other change, a normal restart is enough.

## What each file is for

| File | What it is for |
| --- | --- |
| `hook.py` | Caldera reads this file first. It holds the name and the description, and `enable` adds the addresses of the plugin. |
| `app/skeleton_api.py` | Answers the requests to these addresses. |
| `app/skeleton_svc.py` | Does the work, with the services of Caldera. |
| `gui/views/skeleton.vue` | The page of the plugin. The file has to have the name of the plugin's folder. |
| `docs/skeleton.md` | This text. The fieldmanual plugin puts everything in `docs` into the manual of Caldera. |
| `tests/test_skeleton.py` | Tests of the addresses and of the page. They also check the ones that you add. |

Abilities and adversaries of your own go into a folder `data`, payloads into a folder `payloads`, both as in the stockpile
plugin.

## Who may use it

- Start each address with `/api/v2/plugins/skeleton/`.
- Keep `@for_all_public_methods(check_authorization)` on the class that answers. Without it, an address can be open to everybody.
- Users belong to the red or the blue team. Ask `await self.auth_svc.get_permissions(request)` for the team of the user, and
  hand out only the agents, abilities or operations that match it.

## Example: make an adversary profile and start an operation

Add this function to `app/skeleton_svc.py`. It saves a profile with the given abilities and runs it on the agents of the group
`red`. The new profile and the operation then show up in the web interface like any other.

```python
    async def start_operation(self, ability_ids, access):
        [adversary] = await self.rest_svc.persist_adversary(access, dict(
            name='My profile', description='Made by a plugin', atomic_ordering=[dict(id=ability_id) for ability_id in ability_ids]))
        [operation] = await self.rest_svc.create_operation(access, dict(
            name='My operation', adversary_id=adversary['adversary_id'], group='red', planner='atomic', source='basic', auto_close=1))
        return operation['id']
```

`access` says which team the two belong to. In `app/skeleton_api.py`, take it from the user who asks:

```python
    async def start_operation(self, request):
        """Takes {"abilities": ["<id of an ability>", "<id of the next one>"]}"""
        access = dict(access=tuple(await self.auth_svc.get_permissions(request)))
        ability_ids = (await request.json())['abilities']
        return web.json_response(dict(operation=await self.skeleton_svc.start_operation(ability_ids, access)))
```

And in `enable` of `hook.py`, give it an address:

```python
    app.router.add_route('POST', '/api/v2/plugins/skeleton/operations', skeleton_api.start_operation)
```

To find the abilities, use `await self.data_svc.locate('abilities', match=access)`. It gives only those that the user may see.
The fact source `basic` comes with the stockpile plugin.

## Test it

In the folder of Caldera, with the packages of `requirements-dev.txt`:

```
python3 -m pytest --asyncio-mode=auto plugins/skeleton/tests
```
