from aqt import mw, gui_hooks
from aqt.utils import tooltip

CSS = "Custom Study Session"

def delete_CSS():
    existing = mw.col.decks.by_name(CSS)
    if existing and existing.get("dyn", False):
        mw.col.decks.remove([existing["id"]])
        tooltip("🗑️ Custom Study Session deleted.", 3000)
        mw.reset()

def on_state_change(new_state, old_state):
    if old_state == "review" and new_state == "overview":
        current = mw.col.decks.current()
        if current and current.get("name") == CSS:
            delete_CSS()

gui_hooks.state_did_change.append(on_state_change)
