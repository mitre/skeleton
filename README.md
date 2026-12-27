# Caldera plugin: Skeleton

Skeleton is a template for your own Caldera plugin. The new plugin starts with a page in the web interface, an address that
the page asks, a test and a text for the manual.

## Make a plugin

In the folder of Caldera:

```
cd plugins
git clone https://github.com/mitre/skeleton.git
python3 skeleton/plugin-init.py
```

The script asks for a name and a description. It makes the new plugin in a folder of its own beside `skeleton`, for example
`plugins/mytool`. After that you can delete the `skeleton` folder.

To see your plugin, add its name to the list `plugins` in `conf/local.yml` and start Caldera with
`python3 server.py --build`.

[docs/skeleton.md](docs/skeleton.md) says what each file is for, how to build the page again and how to run the tests. Your
plugin gets a copy of it.

## Caldera versions

Tried with Caldera 5.3.0 and the current master.
