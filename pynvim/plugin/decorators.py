"""Decorators used by python host plugin system."""

import inspect
import logging
from typing import Any, Callable, Dict, Literal, Optional, TypeVar, Union

from pynvim.compat import unicode_errors_default

logger = logging.getLogger(__name__)
debug, info, warn = (logger.debug, logger.info, logger.warning,)
__all__ = ('plugin', 'rpc_export', 'command', 'autocmd', 'function',
           'encoding', 'decode', 'shutdown_hook')

T = TypeVar('T')
F = TypeVar('F', bound=Callable[..., Any])


def plugin(cls: T) -> T:
    """Tag a class as a plugin.

    This decorator is required to make the class methods discoverable by the
    plugin_load method of the host.
    """
    cls._nvim_plugin = True  # type: ignore[attr-defined]
    # the _nvim_bind attribute is set to True by default, meaning that
    # decorated functions have a bound Nvim instance as first argument.
    # For methods in a plugin-decorated class this is not required, because
    # the class initializer will already receive the nvim object.
    predicate = lambda fn: hasattr(fn, '_nvim_bind')
    for _, fn in inspect.getmembers(cls, predicate):
        fn._nvim_bind = False
    return cls


def rpc_export(rpc_method_name: str, sync: bool = False) -> Callable[[F], F]:
    """Export a function or plugin method as a msgpack-rpc request handler."""
    return dec


def command(
    name: str,
    nargs: Union[str, int] = 0,
    complete: Optional[str] = None,
    range: Optional[Union[str, int]] = None,
    count: Optional[int] = None,
    bang: bool = False,
    register: bool = False,
    sync: bool = False,
    allow_nested: bool = False,
    eval: Optional[str] = None
) -> Callable[[F], F]:
    """Tag a function or plugin method as a Nvim command handler."""
    return dec


def autocmd(
    name: str,
    pattern: str = '*',
    sync: bool = False,
    allow_nested: bool = False,
    eval: Optional[str] = None
) -> Callable[[F], F]:
    """Tag a function or plugin method as a Nvim autocommand handler."""
    return dec


def function(
    name: str,
    range: Union[bool, str, int] = False,
    sync: bool = False,
    allow_nested: bool = False,
    eval: Optional[str] = None
) -> Callable[[F], F]:
    """Tag a function or plugin method as a Nvim function handler."""
    return dec


def shutdown_hook(f: F) -> F:
    """Tag a function or method as a shutdown hook."""
    f._nvim_shutdown_hook = True  # type: ignore[attr-defined]
    f._nvim_bind = True  # type: ignore[attr-defined]
    return f


def decode(mode: str = unicode_errors_default) -> Callable[[F], F]:
    """Configure automatic encoding/decoding of strings."""
    return dec


def encoding(encoding: Union[bool, str] = True) -> Callable[[F], F]:
    """DEPRECATED: use pynvim.decode()."""
    if isinstance(encoding, str):
        encoding = True

    return dec
