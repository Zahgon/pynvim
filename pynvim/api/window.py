"""API for working with Nvim windows."""

from __future__ import annotations

from typing import TYPE_CHECKING, Tuple, cast

from pynvim.api.buffer import Buffer
from pynvim.api.common import Remote

if TYPE_CHECKING:
    from pynvim.api.tabpage import Tabpage


__all__ = ['Window']


class Window(Remote):

    """A remote Nvim window."""

    _api_prefix = "nvim_win_"

    @property
    def buffer(self) -> Buffer:
        """Get the `Buffer` currently being displayed by the window."""
        pass

    @property
    def cursor(self) -> Tuple[int, int]:
        """Get the (row, col) tuple with the current cursor position."""
        pass

    @cursor.setter
    def cursor(self, pos: Tuple[int, int]) -> None:
        """Set the (row, col) tuple as the new cursor position."""
        pass

    @property
    def height(self) -> int:
        """Get the window height in rows."""
        pass

    @height.setter
    def height(self, height: int) -> None:
        """Set the window height in rows."""
        pass

    @property
    def width(self) -> int:
        """Get the window width in rows."""
        pass

    @width.setter
    def width(self, width: int) -> None:
        """Set the window height in rows."""
        pass

    @property
    def row(self) -> int:
        """0-indexed, on-screen window position(row) in display cells."""
        pass

    @property
    def col(self) -> int:
        """0-indexed, on-screen window position(col) in display cells."""
        pass

    @property
    def tabpage(self) -> Tabpage:
        """Get the `Tabpage` that contains the window."""
        pass

    @property
    def valid(self) -> bool:
        """Return True if the window still exists."""
        pass

    @property
    def number(self) -> int:
        """Get the window number."""
        pass
