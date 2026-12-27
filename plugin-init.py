"""Makes a new plugin from this template, in a folder beside this one."""
import keyword
import re
import shutil
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent
NOT_COPIED = shutil.ignore_patterns('.git', '__pycache__', '.DS_Store', 'README.md', Path(__file__).name)

README = """# Caldera plugin: {title}

{description}

[docs/{name}.md](docs/{name}.md) says what each file is for and how to turn the plugin on.
"""

SUPPORT_MESSAGE = """
Congratulations on creating your own plugin: {folder}
We are happy to help with support questions.

To see it in action, add {name} to the list "plugins" in conf/local.yml and start Caldera with --build.
docs/{name}.md in the new folder says more.
"""


def get_plugin_name():
    while True:
        name = input('Plugin name (single word): ').strip().lower()
        if not (name.isascii() and name.isidentifier()) or keyword.iskeyword(name):
            print('Take one word of letters, digits and _ that begins with a letter and is no word of Python.')
        elif (TEMPLATE.parent / name).exists():
            print(f'The name {name} is taken: {TEMPLATE.parent / name} is there already.')
        else:
            return name


def make_plugin(name, description):
    folder = TEMPLATE.parent / name
    shutil.copytree(TEMPLATE, folder, ignore=NOT_COPIED)
    words = {"'A template for new plugins'": repr(description), 'A template for new plugins': description,
             'Skeleton': name.capitalize(), 'skeleton': name}
    words = {word.encode(): new.encode() for word, new in words.items()}
    for path in sorted(folder.rglob('*'), reverse=True):  # what is in a folder comes before the folder itself
        if path.is_file():
            path.write_bytes(re.sub(b'|'.join(words), lambda found: words[found[0]], path.read_bytes()))
        path.rename(path.with_name(path.name.replace('skeleton', name)))
    (folder / 'README.md').write_text(README.format(title=name.capitalize(), name=name, description=description), encoding='utf-8')
    return folder


if __name__ == '__main__':
    plugin_name = get_plugin_name()
    plugin_folder = make_plugin(plugin_name, input('Plugin description: ').strip())
    print(SUPPORT_MESSAGE.format(folder=plugin_folder, name=plugin_name))
