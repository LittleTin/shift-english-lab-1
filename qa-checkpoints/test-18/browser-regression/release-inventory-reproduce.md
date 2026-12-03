# Test 18 · regenerate private inventory

These are build and checksum instructions, not a release or an exam lock. Do not deploy the lightweight inventory site.

1. Use a checkout containing the pinned baselines and Python 3.12+ with `ffprobe` and `ffmpeg`. From that checkout use this directory's `build.py --repo <checkout> --out <new-candidate>`. Its main is `692d2f1d4c44d165d6e4044a82c9bdef539e4460`; the exact build-proof JSON is produced next to the candidate.
2. Extract `authoring/test-18` from `faab19a9544d25fa84f33a67d00b1d72a6941cbe` to an intake root that preserves that prefix. It contains the question-lock v2 (Chinese only); the 108 Opus/54 intake receipts remain the original v1 recording lineage with the G050 supplement. From `b033ac983348bb9abfc9cb7e3499559680977c5c` obtain exactly these Git blobs under `tools/release_qa_v151/`: `exam_lock.py` (`2177e4ea79faa1455a01a3f9317a3ea616e6f4e9`), `continuous_contract.py` (`1886413a0083b649c8f8c75b9da2466d80b1b547`), `group_layout.py` (`f215ef05ca5112b125c8a9bab8b459d8a7b1a615`). Read the inherited `assets/scenes/formal-example.svg` from the pinned main (`cb6d0b7092acf2e19f0f8c158db80715f91c4527`).
3. Run without Python optimization:
   ```sh
   python normalize-release-inventory.py --intake <intake-root> --candidate <candidate> --build-proof <candidate-build-proof.json> --exam-tools <release_qa_v151> --example-svg <formal-example.svg> --out <new-inventory-dir>
   python <release_qa_v151>/exam_lock.py snapshot --source <new-inventory-dir>/source --site <new-inventory-dir>/site --exam test-18 --out <new-inventory-dir>/draft-inventory.json
   ```
4. Check SHA-256s against `expected-draft-inventory.json`. Production bytes and native browser results still need the complete site; this projection checks the governed question, group, and media inventory only. Missing external native evidence must never be replaced by automatically marking a gate passed.
