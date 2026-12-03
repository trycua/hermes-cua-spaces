"""Guard the backend hook signature that Hermes core calls on every execute()."""

import inspect

from hermes_cua_spaces.environment import CuaSpaceEnvironment


def test_wrap_command_accepts_cwd_fallback() -> None:
    """Core >= 0.23.6 passes cwd_fallback to BaseEnvironment._wrap_command.

    The override must accept and forward it, or every terminal/file/code tool
    dies with ``TypeError: ... unexpected keyword argument 'cwd_fallback'``
    before any command runs (see issue #20).
    """
    parameters = inspect.signature(CuaSpaceEnvironment._wrap_command).parameters
    assert "cwd_fallback" in parameters
