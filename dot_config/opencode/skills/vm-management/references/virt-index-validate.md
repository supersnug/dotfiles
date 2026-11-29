# virt-index-validate — validate a builder template index

`virt-index-validate "$stage/index"` accepts a **local** signed or unsigned index file. A nonzero exit means fix the reported syntax/format problem before exposing the repository. For consumers on old versions, `man virt-index-validate` lists compatibility checks.

A passing index-format check does not establish trust in the signer, availability of the image URL or bootability. Verify the expected signing identity and perform a builder test for those requirements.
