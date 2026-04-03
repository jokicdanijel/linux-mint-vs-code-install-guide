# Code Citations
# Dieses Verzeichnis ist ein Python-Paket.
## License: unbekannt

from wsgiref.handlers import BaseCGIHandler


[Source 1][1]

```BaseCGIHandler
"${_OLD_VIRTUAL_PATH:-}" ] ; then
        PATH="${_OLD_VIRTUAL_PATH:-}"
        export PATH
        unset _OLD_VIRTUAL_PATH
    fi
    if [ -n "${_OLD_VIRTUAL_PYTHONHOME:-}" ] ; then
        PYTHONHOME="${_OLD_VIRTUAL_PYTHONHOME:-}"
        export PYTHONHOME
        unset _OLD_VIRTUAL_PYTHONHOME
```

## License: unbekannt (2)

[Source 2][2]

```bash
-n "${PYTHONHOME:-}" ] ; then
    _OLD_VIRTUAL_PYTHONHOME="${PYTHONHOME:-}"
    unset PYTHONHOME
fi

if [ -z "${VIRTUAL_ENV_DISABLE_PROMPT:-}" ] ; then
    _OLD_VIRTUAL_PS1="${PS1:-}"
    PS1="(
```

## License: unbekannt (3)

[Source 3][3]

```bash
{PYTHONHOME:-}" ] ; then
    _OLD_VIRTUAL_PYTHONHOME="${PYTHONHOME:-}"
    unset PYTHONHOME
fi

if [ -z "${VIRTUAL_ENV_DISABLE_PROMPT:-}" ] ; then
    _OLD_VIRTUAL_PS1="${PS1:-}"
    PS1="(.venv) $
```

[1]: https://github.com/jamiddle/wifi_qr_code/tree/06418dbe9df2e40578977bb183db89443646030a/venv/bin/activate
[2]: https://github.com/BartPzn/goldTrust-/tree/89aae60301c542de1d6cd37a5eab9f38f8c2b247/env2/Scripts/activate
[3]: https://github.com/luke-d257/progress_tracker/tree/6036eb3c1d98312b72f15428354a605e0af93d68/progress_tracker/.venv/Scripts/activate
<!--
This file appears to be a Markdown document intended to include a Bash code block.
The code block is currently incomplete. To properly format a Bash code block in Markdown,
use triple backticks followed by "bash" to start the block, and triple backticks to end it.

Example:
```bash
    PS1="(.venv) ${PS1:-}"
    export PS1
fi
if [ -n "${_OLD_VIRTUAL_PATH:-}" ] ; then
    PATH="${_OLD_VIRTUAL_PATH:-}"
    export PATH
    unset _OLD_VIRTUAL_PATH    
fi

# Dieses Verzeichnis ist ein Python-Paket.
````