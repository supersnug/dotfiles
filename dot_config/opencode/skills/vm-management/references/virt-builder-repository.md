# virt-builder-repository — maintain a template repository

Work on a staging directory containing **copies of distributable templates only**. `virt-builder-repository -i "$stage"` processes eligible image files, compresses them and creates/updates the index; `-i` prompts for missing metadata. It is not an inventory command for `/var/lib/libvirt/images`.

For a signing workflow select the authorized key with `--gpg-key`. Review the staged files, validate the resulting index with `virt-index-validate` and test a build from staging before publishing it. See `man virt-builder-repository`.
