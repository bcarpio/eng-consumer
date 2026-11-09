# eng-consumer

A synthetic CONSUMER app in the Engineering workspace for exercising OutcomeOps
cross-workspace symbol resolution (ADR-056). Imports `shared_lib.math_utils`
(grant path, producer `shared-lib` in Cross-Repo) and `global_lib.crypto`
(global path, producer `global-lib` in Global Shared Libraries), calling `add`
and `encrypt` across the workspace boundary.
