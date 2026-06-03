from __future__ import annotations

"""Sane default configuration values for kuu.

This module hosts the default values directly in code ("in pyproj" sense),
so that user-facing configuration (kuunfig) only needs to carry presets and
overrides rather than re-declaring every value.

The defaults defined here are the single source of truth. Presets in the
user configuration are merged on top of these via :func:`apply_defaults`.
"""

from typing import Any, Mapping

# Default values for task execution. These mirror the class-level defaults
# previously hard-coded on ``Task`` so they live in one place.
DEFAULT_MAX_ATTEMPTS: int = 5
DEFAULT_TIMEOUT: float | None = None
DEFAULT_TASK_QUEUE: str = "default"

# Default values for the worker.
DEFAULT_CONCURRENCY: int = 1
DEFAULT_SHUTDOWN_TIMEOUT: float = 30.0
DEFAULT_POLL_INTERVAL: float = 1.0


#: The complete set of sane defaults. User presets are merged on top of this.
DEFAULTS: dict[str, Any] = {
    "max_attempts": DEFAULT_MAX_ATTEMPTS,
    "timeout": DEFAULT_TIMEOUT,
    "task_queue": DEFAULT_TASK_QUEUE,
    "concurrency": DEFAULT_CONCURRENCY,
    "shutdown_timeout": DEFAULT_SHUTDOWN_TIMEOUT,
    "poll_interval": DEFAULT_POLL_INTERVAL,
}


def apply_defaults(config: Mapping[str, Any] | None = None) -> dict[str, Any]:
	"""Merge user-provided ``config`` (presets) on top of the sane defaults.

	Values explicitly set to ``None`` in ``config`` are ignored so that the
	default is preserved; pass an explicit sentinel if you need to override a
	default with ``None``.
	"""
	merged: dict[str, Any] = dict(DEFAULTS)
	if config:
		for key, value in config.items():
			if value is not None:
				merged[key] = value
	return merged
