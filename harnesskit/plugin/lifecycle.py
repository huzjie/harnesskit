"""Plugin lifecycle state machine."""
from enum import Enum


class PluginState(str, Enum):
    REGISTERED = "registered"
    LOADING = "loading"
    ACTIVE = "active"
    ERROR = "error"
    UNLOADED = "unloaded"


_TRANSITIONS = {
    PluginState.REGISTERED: {PluginState.LOADING, PluginState.UNLOADED},
    PluginState.LOADING: {PluginState.ACTIVE, PluginState.ERROR},
    PluginState.ACTIVE: {PluginState.UNLOADED, PluginState.ERROR},
    PluginState.ERROR: {PluginState.LOADING, PluginState.UNLOADED},
    PluginState.UNLOADED: {PluginState.REGISTERED, PluginState.LOADING},
}


def can_transition(frm: PluginState, to: PluginState) -> bool:
    return to in _TRANSITIONS.get(frm, set())
