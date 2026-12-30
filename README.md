# eng-consumer

A synthetic CONSUMER app in the Engineering workspace for exercising OutcomeOps
cross-workspace symbol resolution (ADR-056). Imports `shared_lib.math_utils`
(grant path, producer `shared-lib` in Cross-Repo) and `global_lib.crypto`
(global path, producer `global-lib` in Global Shared Libraries), calling `add`
and `encrypt` across the workspace boundary.

## About

This is a synthetic test fixture for [OutcomeOps](https://github.com/bcarpio/outcome-ops-ai-assist), used to test cross-repo symbol resolution. It pairs with [`shared-lib`](https://github.com/bcarpio/shared-lib) and [`global-lib`](https://github.com/bcarpio/global-lib). Licensed under the [Apache License 2.0](LICENSE).
