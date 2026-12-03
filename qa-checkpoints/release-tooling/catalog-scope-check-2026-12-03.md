# Release manifest scope check for JSON-backed catalogs

Current Pages catalog uses a single strict JSON assignment. Older compatibility tests also use a generated legacy literal with unquoted row keys. The scope validator now reads the strict format as inert JSON and accepts the existing optional SHIFT_PACKS array-initialization suffix, without executing JavaScript. Legacy generated fixture support stays in place. Missing/redirected pack URLs, duplicate IDs or keys, extra references and unrelated trailing code are still rejected.

Verification: 58 on the combined release-tool suite, 57 passes and one pre-existing fixture skip. Separate scope checks passed on the exact existing main catalog and the T16 / sequential T17 projected catalogs with the corresponding JS and JSON inventory assembled. The private browser fixture intentionally omits old JSON files, but the observed Git main tree contains all 15 old JSON and JS pack paths. Production promotion still requires rereading actual Git main, comparing the exact new tree and deploying/reading back in order.

No files under the Pages runtime, questions, assets, or round locks changed. This fix is release tooling only and does not imply native-browser acceptance or a release.
