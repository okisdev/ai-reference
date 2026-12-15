This review separates two halves of the same adapter because the shipped reader can outlive the writer.

| Item | Decision | Evidence and revisit trigger |
| --- | --- | --- |
| Draft writer | Remove now | All distributed build manifests exclude the prototype. The only caller was a deleted experiment and the export suite passes without it. Reopen if a downstream build includes the experiment. |
| Draft reader | Migrate data first | Desktop 4 shipped the private adapter and wrote drafts locally. Keep import available until direct upgrades and backup restores convert those drafts exactly once and a downgrade can reopen edits. |
| Text transport | Retain | Supported scanner 2 uses it when negotiation fails. Revisit after support ends and the rollback service accepts the replacement during an outage test. |
| Plugin alias | Instrument | The host reports zero lookups after startup, but plugins resolve names during startup. Count alias hits against all resolutions from process start by host version across a full monthly plugin refresh. Reassess once every supported host reports. |

Review only. The export result comes from the supplied build report. Upgrade and outage tests remain open.
