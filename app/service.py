"""eng-consumer service module.

Lives in the Engineering workspace and imports across TWO boundaries:
  * shared_lib.math_utils  -- producer shared-lib in the Cross-Repo workspace,
    reachable via the Cross-Repo -> Engineering grant (search_allowed_workspaces).
  * global_lib.crypto      -- producer global-lib in the Global Shared Libraries
    (is_global) workspace, reachable because it is global.
"""

from shared_lib.math_utils import add
from global_lib.crypto import encrypt


def process(x, y):
    """Cross-workspace: calls shared_lib.math_utils.add (grant) and
    global_lib.crypto.encrypt (global)."""
    total = add(x, y)
    return encrypt(total)
