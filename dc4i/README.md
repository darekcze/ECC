# DC4I ECC overlay

Version 0.1.0. Based on upstream ECC v2.2.3, MIT. See manifest.json for pinned upstream commit, source hashes and installed file hashes. This is a conservative, separately maintained adaptation, not the upstream full installer. Upstream license and attribution are preserved.

## Boundary

The existing AIOS lifecycle, runtime, task and knowledge registries, quota controls, permissions and release gates remain authoritative. The overlay supplies eight small, text-only skills for selective agent use. It installs no runtime hooks, MCP servers, background observers, package dependencies, providers, secret handlers, new schedulers or memory vault. It does not duplicate the central skill registry. Runtime agents may select these skills only within the assigned task and authorized capabilities.

## Install / verify / rollback

Run from the reviewed checkout with Python 3 (standard library only):
```sh
python3 -m unittest discover -s dc4i -p 'test_*.py'
python3 dc4i/install.py plan
python3 dc4i/install.py apply
python3 dc4i/install.py status
python3 dc4i/install.py rollback
```
Use --target codex, claude, hermes or openclaw to scope. Codex uses the shared .agents/skills root rather than installing a duplicate in .codex. For intentionally relocated agent state, pass --target NAME --root /absolute/canonical/skills (one target only; inspect the resolved root first). Installer only creates new named folders in existing roots; rejects conflicts, never overwrites modified files and rollback removes exact, standalone matching files only. Re-run status and use the existing registry scan for installation evidence; separately verify native discovery and a bounded real invocation. A file match is not activation or proof of task quality.

For an upgrade, review a pinned upstream revision, update adaptations and regenerate hashes, test a new version, and explicitly reconcile any locally modified copies. No automatic sync. Do not commit machine-specific settings, logs, private project identifiers, provider credentials or personal data to this public fork.

## Benchmark

Start with a fixed nonproduction fixture and one explicitly requested skill. Compare baseline and variant with the same acceptance oracle, report actual session/model/provider, time, token usage, retries and known costs. Unknown fields stay unknown. Keep observed evidence in the authorized project system, not this public fork.
