# CHANGELOG

<!-- version list -->

## v1.91.0 (2026-12-29)

### Chores

- **deps**: Lock file maintenance
  ([`4e3024d`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/4e3024da1a7c90fbd4bc21e00a99190d67ff17d2))

### Continuous Integration

- Add ntfy notifications via ci-templates
  ([`beae725`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/beae725abdff003845d8c53edb543dba6a609aeb))

- Migrate docs workflows and releases from Gitea to GitLab
  ([`009e9ef`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/009e9efe8239536a56c19dac54b7a56660103846))

### Documentation

- Auto-sync documentation infrastructure
  ([`2214c6e`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/2214c6e814726ff205ec97529e46e3d4e608e0d3))

- Auto-sync documentation infrastructure
  ([`b176fd5`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/b176fd576747d261e7a0e872c9888e595ac64bc7))

- Document valkey Sentinel HA preset and add GitLab page
  ([`3a15e7f`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/3a15e7fbcfd84d4323130492e3741347e217d836))

- **blog**: Update CI/CD and source url to GitLab
  ([`82447b0`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/82447b0e26d822df74085606879c8ee8f3b59a76))

- **gitlab**: Document backup retention policy
  ([`0a9d6e1`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/0a9d6e1dfb842d81f8c490d61628dcc225987e45))

- **gitlab**: Document runner, KAS, and Harbor integration
  ([`932e2c3`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/932e2c3bda753643e6a6b3899484089c869d4f86))

- **gitlab**: Document Tailscale SSH and backup flow
  ([`cfbaa2f`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/cfbaa2f3ad9f4dfdb53e485873859f888cacfd09))

- **gitlab**: Document valkey-renovate instance
  ([`34081e4`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/34081e46d937155e89fc4fbf07152bdac3011af5))

- **gitlab**: Note db backup skip and postgres 19 image pin
  ([`8c5085c`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/8c5085cfdb734c46cdcbb43286c756d9809cfc8f))

- **gitlab**: Note gitlab-sshd and post-quantum ssh key support
  ([`0dc2aa9`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/0dc2aa9bc9e668fc1239a3507bdd2ed345ce07df))

- **gitlab,blog**: Document shared buildkitd service
  ([`cfc9559`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/cfc955911a75995c12f0c0d13f178d9dc71ea3bd))

- **pocket-id-client,common-helpers,blackbox**: Document m2m mode and oauth2 probing
  ([`fd53f68`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/fd53f6868c6ee593d7a159f3fe1f75d28767d544))

### Features

- Prettier
  ([`111e765`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/111e7655dfea8203e2a043d909ec635db406284b))

- Sync docs
  ([`06bbbfb`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/06bbbfbcc790799c075731ca45d640bc6a6c7fa6))

- Update agents
  ([`0b78cd6`](https://gitlab.alexlebens.dev/homelab/docs/-/commit/0b78cd6d8693017108f9ec728bbabc6531245a34))


## v1.90.2 (2026-12-27)

### Bug Fixes

- **release**: Trigger patch releases on docs commits
  ([`c97cce8`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c97cce8ae4106bbacc47c71f6857e4bf4cfa198d))

### Documentation

- Auto-sync documentation infrastructure
  ([`d187996`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d18799629ea00b6c258cc5e14b7c1de0be4a7859))

- Auto-sync documentation infrastructure
  ([`92fc2c9`](http://gitea.alexlebens.dev/alexlebens/docs/commit/92fc2c94193718b2e8c7f2333e0825f93d0074cb))

- Auto-sync documentation infrastructure
  ([`f8c9d10`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f8c9d104d1fdef50434dd6150dd9c1f9887bf6a6))

- Auto-sync documentation infrastructure
  ([`cf6cdca`](http://gitea.alexlebens.dev/alexlebens/docs/commit/cf6cdcacbeaf210106945bcbcccb4765b53ddf00))

- **blackbox**: Document cross-cluster cl01tl/cl02tl probing topology
  ([`392cfe0`](http://gitea.alexlebens.dev/alexlebens/docs/commit/392cfe00d4104a617f7ebbb480a657d9fee2f2a6))

- **cl02tl**: Add nut-server and mediamtx app docs and update rollout plan
  ([`025886a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/025886a6ca15b79735e2ef0e3e559b1d5d1cebfc))

- **cl02tl**: Mark nut-server and mediamtx migrations complete in rollout plan
  ([`f7819dc`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f7819dc93af1c353d276fe866273d2826085f452))

- **cl02tl**: Promote rollout lessons learned and add USB passthrough guide
  ([`5365cc8`](http://gitea.alexlebens.dev/alexlebens/docs/commit/5365cc8402855598dc0bf28427df95db1bc8f89e))

- **cl02tl**: Record talos-itp-e01 and talos-3tr-xue workers in rollout plan
  ([`8ead4a4`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8ead4a4aad20a9c6cf17b9b4d7821f4c67309d63))

- **cl02tl**: Reference consolidated pxe schematics path
  ([`8cd4b54`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8cd4b54a66f962cb6fcb960abb35940ea30b1180))

- **cl02tl**: Remove ps08rp/ps09rp app docs, update hardware docs, archive rollout plan
  ([`44ad873`](http://gitea.alexlebens.dev/alexlebens/docs/commit/44ad87397b78e9c08dedb710bd1dfeaf1d956d2e))

- **cl02tl**: Rename talos-1kd-9rz to talos-vn5-68c
  ([`c21b927`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c21b9278a1d9a8d3c1de353ad7d1de417dae8b16))

- **cl02tl**: Rename talos-ibk-qnk to talos-cm7-qxj
  ([`184e53d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/184e53dba35efc74c6093ccb7237a3506c80893d))

- **cl02tl**: Rename talos-ij2-07b to talos-lwc-dyj
  ([`cb25814`](http://gitea.alexlebens.dev/alexlebens/docs/commit/cb25814f272f39a5ed72d40d0af20f3a01343b2f))

- **cl02tl**: Update generic-device-plugin /dev mount description
  ([`01706c4`](http://gitea.alexlebens.dev/alexlebens/docs/commit/01706c4eceb515bb3de956b0925ed640a96edbaf))

- **lychee**: Document concurrent workers and sync queue guard
  ([`8cea524`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8cea5247555336ad4545a41d55cdf0ac419b6cf1))

- **openbao**: Add multi-cluster CLI auth and boar SSH signing guide
  ([`f5fec22`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f5fec2222f9af2e2365bdfb90c5344bf00997db7))

- **ps02sn**: Document NFS 1MiB max_block_size tuning and update hardware specs
  ([`3bf79c0`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3bf79c0851c24b7de401dcd0e0f3037b7eeaf614))

- **ps02sn**: Document node-exporter folder size metrics and dashboard panels
  ([`84135f3`](http://gitea.alexlebens.dev/alexlebens/docs/commit/84135f31621c626578baec777c7af2a0d32d616a))

- **ps02sn**: Note /volume1/Garage exclusion from folder size metrics
  ([`9df0546`](http://gitea.alexlebens.dev/alexlebens/docs/commit/9df0546848c5ecb8e84dc95aa121d9071f0cef53))

- **ps02sn**: Note uniform NFS mountOptions across all 24 cl01tl charts
  ([`f0862d3`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f0862d340bcc015a82b2cc67e78dc4cb427df932))

- **pxe**: Document native RPi 4 TFTP boot and GRUB requirement
  ([`59276f8`](http://gitea.alexlebens.dev/alexlebens/docs/commit/59276f8f98a888d9ada4573d968101c13bb25066))

- **pxe**: Document U-Boot + booti RPi 4 PXE boot flow
  ([`a2e2e42`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a2e2e427939d3157705a125289a8c7ee7b1a95d4))

- **pxe,openbao**: Document U-Boot automation, UniFi DHCP quirk, and DAC_OVERRIDE
  ([`7886230`](http://gitea.alexlebens.dev/alexlebens/docs/commit/7886230a255d107adfb61f2dda37f12776060115))


## v1.90.1 (2026-12-26)

### Bug Fixes

- **docs**: Remove missing blocky dark logo on cl02tl
  ([`f44683e`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f44683e2889120535c83c9e78366db4467432b59))

### Chores

- **deps**: Update zensical to v0.1.8
  ([`b37170b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/b37170b568c470c74a8da14086cb993f04d2fd55))

### Documentation

- Auto-sync documentation infrastructure
  ([`b0e1ed3`](http://gitea.alexlebens.dev/alexlebens/docs/commit/b0e1ed3ea843a517256f54237a00c55f667e2726))

- Auto-sync documentation infrastructure
  ([`d67dfc6`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d67dfc65415fb844fa86e8a22ff344a3d75abcb6))

- Auto-sync documentation infrastructure
  ([`b0a3c9a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/b0a3c9aa0e33b36a1e3bb85541f1a7c32b7015b4))

- Auto-sync documentation infrastructure
  ([`ecd4aa6`](http://gitea.alexlebens.dev/alexlebens/docs/commit/ecd4aa6cc1eeaf027ea2c5c997218f9bdf8850a0))

- Remove ps08rp/ps09rp references for migrated services
  ([`5376dd1`](http://gitea.alexlebens.dev/alexlebens/docs/commit/5376dd1f51799cdad777f9337c3ad10edd6a7c6e))

- **cl01tl**: Add gateway-api application page
  ([`52eb9f6`](http://gitea.alexlebens.dev/alexlebens/docs/commit/52eb9f62ab7fae5b6a66d0498ec0381c12f68484))

- **cl02tl**: Add blackbox exporter docs
  ([`61f37a1`](http://gitea.alexlebens.dev/alexlebens/docs/commit/61f37a1f53b2d46b05bbdf3719026ac90686d13a))

- **cl02tl**: Add blocky/external-dns docs and mark chrony complete
  ([`afb4128`](http://gitea.alexlebens.dev/alexlebens/docs/commit/afb4128e440fcacd15d89a95564575414aad499d))

- **cl02tl**: Add cert-manager application page
  ([`ef47a47`](http://gitea.alexlebens.dev/alexlebens/docs/commit/ef47a475b29dfaf53c86eb3cf76b04072ea0e84a))

- **cl02tl**: Add chrony docs and mark headlamp complete
  ([`54732f1`](http://gitea.alexlebens.dev/alexlebens/docs/commit/54732f16df37f567e11940d1f25de895cf87261f))

- **cl02tl**: Add gateway-api application page
  ([`4034ceb`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4034ceb0d45604481051cc747e257496a058635a))

- **cl02tl**: Add metrics-server application page
  ([`08e6990`](http://gitea.alexlebens.dev/alexlebens/docs/commit/08e699051f3327568d6e14f8582fdaa853eab176))

- **cl02tl**: Add OpenBao app page and update platform rollout plan
  ([`c10c05b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c10c05b7a30e799d263edfa4edb28d76ec95ce52))

- **cl02tl**: Add reloader and external-secrets pages
  ([`7424b32`](http://gitea.alexlebens.dev/alexlebens/docs/commit/7424b324dafe5bb3f42df518399ac4a54efe23e7))

- **cl02tl**: Add reloader application page
  ([`fc5952d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/fc5952def47e5c8bb685a14b30b8e84fb8cd2b60))

- **cl02tl**: Add tailscale-operator doc, update blocky and rollout plan
  ([`6a7180c`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6a7180c2fae5356b4943df4857d9249e674862d4))

- **cl02tl**: Add traefik application page
  ([`d09544d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d09544d6637085410770727a4fd368e444d7ba4a))

- **cl02tl**: Add version-checker application doc and update rollout plan
  ([`1bcf356`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1bcf3568c2f46d92b1c0e339f22caa90c3443245))

- **cl02tl**: Clarify OpenBao transit auto-unseal and DR boundaries
  ([`3250253`](http://gitea.alexlebens.dev/alexlebens/docs/commit/325025396950feefa29fc59171d8b2f0f024da7d))

- **cl02tl**: Document alloy, kube-state-metrics, and Phase 1/2 rollout status
  ([`88e67d7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/88e67d773981bda000a39a9305d2feec3a9d5f0b))

- **cl02tl**: Document alloy, kube-state-metrics, prometheus-operator-crds, and rollout status
  ([`1f87577`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1f87577f47c1f9c05a5d76a19777eb152dcd7876))

- **cl02tl**: Document Pocket ID OIDC auth for OpenBao
  ([`58b0c17`](http://gitea.alexlebens.dev/alexlebens/docs/commit/58b0c1743e18037c7c5647094a87625beccd3850))

- **cl02tl**: Document standalone headlamp deployment
  ([`b02b067`](http://gitea.alexlebens.dev/alexlebens/docs/commit/b02b0672228eb54d19062fc58da4547869d3d467))

- **cl02tl**: Document talos etcd jobs and sync schedules
  ([`6cc10fd`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6cc10fdf5279f1db654066ac00b3a16bca6f9b41))

- **cl02tl**: Mark blocky and external-dns complete
  ([`0e7fdc8`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0e7fdc8af7eca48a066c9259543429f5f0684e95))

- **cl02tl**: Move cloudflare-ddns and add kubelet-serving-cert-approver
  ([`83a4f88`](http://gitea.alexlebens.dev/alexlebens/docs/commit/83a4f8846c2546f42928694d6a27156a6f9c0578))

- **cl02tl**: Note Kargo manages cl02tl and mark Phase 2 complete
  ([`9c1b09b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/9c1b09bd9335ffd31079dcafedf62fefb7c45482))

- **cl02tl**: Note verified kubelet TLS and removal of insecure flags
  ([`e117f2b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e117f2b42646b3d17419645556443a03fa43f054))

- **cl02tl**: Organize Phase 3 app rollout plan and mark Phase 2 complete
  ([`d89746d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d89746d9d482d226b496455f661160a94add5394))

- **cl02tl**: Update Phase 1 status and document RPi 4 EDK2/ACPI fallback
  ([`e70966a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e70966a04da425ee1d95463d5e845f899769ca0b))

- **cl02tl**: Update Phase 1 status, defer external-dns, and document RPi 4 EDK2/ACPI fallback
  ([`1380364`](http://gitea.alexlebens.dev/alexlebens/docs/commit/13803642e7f6156f1d3ebd32f61efb7ecdc52742))

- **cl02tl**: Update phase 3 cutover and common-helpers probe docs
  ([`284bff2`](http://gitea.alexlebens.dev/alexlebens/docs/commit/284bff285fb48e4da691ed4d7c90f8fc8b843132))

- **cl02tl**: Update phase 3 cutover and common-helpers probe docs
  ([`e5b627d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e5b627de315f1b5a22cf5414527bef584a5252ee))

- **cl02tl**: Update remote_write docs for thanos-receive
  ([`fa7da45`](http://gitea.alexlebens.dev/alexlebens/docs/commit/fa7da45e05f2a213477636bc0a02694fc6e25424))

- **cl02tl**: Update rollout plan with current phase 3 status
  ([`f4762e9`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f4762e9aeafb3adf578ca5c314a61bdd1c70778c))

- **helm-charts**: Add gateway-api chart documentation
  ([`c995dd5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c995dd5e9dc262b54583cbc346c644031be46931))

- **kargo**: Document delete step in promotion pipeline
  ([`2073963`](http://gitea.alexlebens.dev/alexlebens/docs/commit/2073963fd919a2f4c047de45baa890471ec3db56))

- **openbao**: Document cl01tl transit auto-unseal via cl02tl
  ([`1efaec7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1efaec76134aabd40fb747726efa193a3fa195c0))

- **plans**: Add talos and kubernetes credential lifecycle plan
  ([`c551ef5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c551ef550b68b5f2316594c343f62d914cef549d))

- **plans**: Add version-checker, tailscale-operator/blocky, and talos etcd jobs to cl02tl rollout
  ([`e7082cf`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e7082cf27739398724dc04e13017c6343929cefc))

- **plans**: Detail phase 4 usb migration and generic-device-plugin steps
  ([`ec5d4d7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/ec5d4d7c1b7a50349a1fc8a7888e1a89fcf83d7e))

- **ps08rp,ps09rp**: Remove blackbox-exporter pages
  ([`96ec771`](http://gitea.alexlebens.dev/alexlebens/docs/commit/96ec771fac18942493bb42fb483eb2ce192cb7a9))

- **tailscale**: Document cl02tl operator, blocky exposure, and HA routes
  ([`caf9912`](http://gitea.alexlebens.dev/alexlebens/docs/commit/caf99122a9ce5127151589c36d779a2ab6190a9a))


## v1.90.0 (2026-12-22)

### Bug Fixes

- **ci**: Migrate workflow linter references from jactionlint to arbitre
  ([`8708fa0`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8708fa07eaeba83c2d11e8bc9c21114bff885c2e))

### Chores

- **deps**: Lock file maintenance
  ([`514ba5d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/514ba5d7159b936c6f9dd5bc672acbf4b49dc032))

- **deps**: Replace dependency jactionlint with arbitre
  ([`92698a3`](http://gitea.alexlebens.dev/alexlebens/docs/commit/92698a3aa3b0de2a734a32f0a1c8db31f7cf2846))

- **deps**: Update dependency arbitre to v3.1.0
  ([`de92b8a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/de92b8a4f3dea7386e52c61e2b5c0c317643bd88))

- **deps**: Update dependency croniter to v8.0.1
  ([`196d837`](http://gitea.alexlebens.dev/alexlebens/docs/commit/196d837cfe556366c337bebe78cb34a50df6bc7a))

- **deps**: Update dependency uv to v0.14.0
  ([`5716ff8`](http://gitea.alexlebens.dev/alexlebens/docs/commit/5716ff82b9b28ff5f7f19f17e7339c92b581237d))

### Documentation

- Auto-sync documentation infrastructure
  ([`e0c20b5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e0c20b537bf2fdc26ab4eee36ff9b0bb72751a96))

- Auto-sync documentation infrastructure
  ([`3960bb5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3960bb5478593b3c5d659b25b86f65ad1ba02da1))

- Auto-sync documentation infrastructure
  ([`504a54b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/504a54b371859cc854b48177ffb588669f88e805))

- Update vaultwarden and pocket-id-client
  ([`80e6ffb`](http://gitea.alexlebens.dev/alexlebens/docs/commit/80e6ffb364d2e7c7df74210011056203ba18a7dc))

- **cl01tl**: Add topolvm application page
  ([`c0e73e7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c0e73e7ad4ee4ceecc3fad3ba7474acb54029673))

- **cl01tl**: Archive rpi-local-routing after VLAN 4 migration
  ([`3d25053`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3d25053b497c32d198a4d75f78e3378c03bdb77b))

- **cl01tl**: Document directRoutingSkipUnreachable for dual-VLAN migration
  ([`38a336b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/38a336b4bfeaf962dd95334a72db7c2d9a366429))

- **cl01tl**: Remove local-path-provisioner and update TopoLVM links
  ([`555af53`](http://gitea.alexlebens.dev/alexlebens/docs/commit/555af533626d82f4312aa1a08209f79e1fc74a61))

- **cl01tl**: Update BGP migration note for autoDirectNodeRoutes
  ([`437ac73`](http://gitea.alexlebens.dev/alexlebens/docs/commit/437ac73994f23961c642ceb23f8eec8a9f3889c5))

- **cl01tl**: Update BGP routing docs for VLAN 4 migration
  ([`6625f2b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6625f2be1f6839082f0bcd6dbd76f95788f265d9))

- **cl01tl**: Update NUC hardware pages, TopoLVM, garage-b, and Gitea runners
  ([`1eb6957`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1eb695775f3b0702a42aaf5b3440eb0c872325ec))

- **common-helpers**: Update for 2.0.0 removal of kargo templates
  ([`b8ac6bf`](http://gitea.alexlebens.dev/alexlebens/docs/commit/b8ac6bfeee31144be80a7250169026a9d3b04c3a))

- **config**: Add ps02sn PXE boot and recovery runbook
  ([`6f48a6a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6f48a6aa3caba80424665f6fb36a804d5c7435fa))

- **garage-b**: Update cluster size from 3-node to 5-node
  ([`47f08d5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/47f08d50ddd7c5ffeec98e2eab005036ba7ab4ce))

- **helm-charts**: Document control-plane pinning for valkey and postgres-cluster
  ([`b6f34de`](http://gitea.alexlebens.dev/alexlebens/docs/commit/b6f34de2d10975cee1629015b1e746442cff4bb6))

- **helm-charts**: Update valkey and postgres-cluster storageClass defaults
  ([`e0da5b7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e0da5b7be12a1f461ef20ea4472bd1760c50e419))

- **infrastructure**: Remove bun from mise toolchain list
  ([`ae979ef`](http://gitea.alexlebens.dev/alexlebens/docs/commit/ae979effc8d05fa26a1849423ac3628a64934e91))

- **infrastructure**: Update workflow linter references from jactionlint to arbitre
  ([`0c2ba53`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0c2ba535dae90d3247134b33753d43fc5547856f))

- **kargo**: Document multi-cluster sync-kargo-projects and cluster onboarding
  ([`45d2ea8`](http://gitea.alexlebens.dev/alexlebens/docs/commit/45d2ea8e6e5716ec61288fcd9b911947bec83a1d))

- **plans**: Add cl02tl platform rollout and ps08rp/ps09rp subsumption plan
  ([`c3a8bcc`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c3a8bcc1f91bfc125e6134ec372546d1dc8c9c11))

- **topolvm**: Document Prometheus monitoring and Grafana dashboard
  ([`addde8e`](http://gitea.alexlebens.dev/alexlebens/docs/commit/addde8ec27a51a365bcc6eb8c34a15038ce7edf1))

### Features

- Add folder
  ([`d3d7ed9`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d3d7ed9a41b99c01fe83be096e257d69262d5e15))

- Sync docs
  ([`b361955`](http://gitea.alexlebens.dev/alexlebens/docs/commit/b361955edfd7947116277971e75fb90b69ac082c))

- Sync docs
  ([`a537159`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a53715931d325e214b138bc9731940172e490d1d))


## v1.89.2 (2026-12-20)

### Chores

- **deps**: Update dependency ruff to v0.17.8
  ([`8ec5530`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8ec5530a232a20c74ea19dd2c543507683cc54ea))

- **deps**: Update dependency uv to v0.13.16
  ([`3abcff5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3abcff547b4e287d6b8d32b995d3dfc32d36f4c4))

- **deps**: Update dependency uv to v0.13.17
  ([`538cdfd`](http://gitea.alexlebens.dev/alexlebens/docs/commit/538cdfdef12d308b980a680348c464a09d142181))

- **deps**: Update zensical to v0.1.7
  ([`1fb7d26`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1fb7d26b7bc74e8e156885aa2887d1d3b8e4fbec))

### Documentation

- Auto-sync documentation infrastructure
  ([`c7fcb55`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c7fcb55b50483c21063d3567287f1431115985e9))

- Auto-sync documentation infrastructure
  ([`af3ca44`](http://gitea.alexlebens.dev/alexlebens/docs/commit/af3ca44b8e0b2fe68c5d955d01eb741e137eccf0))

- Auto-sync documentation infrastructure
  ([`02ac303`](http://gitea.alexlebens.dev/alexlebens/docs/commit/02ac303fb24c488f66a3801bfbcf62395f10a7a3))

- Auto-sync documentation infrastructure
  ([`41b10f9`](http://gitea.alexlebens.dev/alexlebens/docs/commit/41b10f9c858a3ad95a6fdf70af092ceda74be0dc))

- Auto-sync documentation infrastructure
  ([`d81a760`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d81a760c0d5f02854b4c5b3ed8a1d889cd62f9b0))

- Auto-sync documentation infrastructure
  ([`0723b3a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0723b3aff487e2ba34e8aff2ebd8d3e63d8931ca))

- **kube-prometheus-stack**: List temperatures dashboard
  ([`6cb0915`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6cb09158d600de65713580d924e50346dbc69017))


## v1.89.1 (2026-12-16)

### Chores

- **deps**: Lock file maintenance
  ([`991511c`](http://gitea.alexlebens.dev/alexlebens/docs/commit/991511cf218d16dac80f755f1c5c817f483b6448))

- **deps**: Update dependency croniter to v8
  ([`538e043`](http://gitea.alexlebens.dev/alexlebens/docs/commit/538e04367129cec7e8c62087272fbfe284076968))

- **deps**: Update dependency prettier to v3.10.3
  ([`5afb93c`](http://gitea.alexlebens.dev/alexlebens/docs/commit/5afb93ceac3568997565ae7adc4b4c32eb5c21d5))

- **deps**: Update dependency pyyaml to v6.0.5
  ([`7a8ef9d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/7a8ef9da731a98ed980c6b7f2f4fcc716503b2d6))

### Documentation

- Auto-sync documentation infrastructure
  ([`dff9182`](http://gitea.alexlebens.dev/alexlebens/docs/commit/dff9182cc05e3c8b0bf0329b0c76d3a3631ccf17))

- Auto-sync documentation infrastructure
  ([`6e95c63`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6e95c63420574d480319289c01fdbd21080b4682))

- Auto-sync documentation infrastructure
  ([`4896dd7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4896dd7b4dba0c177a1a848ef85301c7d2b3e435))

- Auto-sync documentation infrastructure
  ([`486df06`](http://gitea.alexlebens.dev/alexlebens/docs/commit/486df06284b353e8c983853bd0eb1b41b4b5e103))

- **bgp-routing**: Clarify cilium stays on native routing until VLAN 4 migration
  ([`8ce3143`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8ce31438904690bf4ce326880afa7fb2ed74e8cb))

- **cl01tl**: Remove stale podAntiAffinity notes from jellyfin and plex
  ([`1058a3d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1058a3d3196cca09885c405d4369120fd09384c2))

- **rook-ceph**: Note control-plane scheduling for operator
  ([`e8ac033`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e8ac033a2dbc0d476bbc9de5cd12a31e997fb17d))


## v1.89.0 (2026-12-14)

### Chores

- **deps**: Update dependency jactionlint to v2.7.2
  ([`91b87a8`](http://gitea.alexlebens.dev/alexlebens/docs/commit/91b87a87797e64faf32485db3d50e1c2b76be367))

- **deps**: Update dependency uv to v0.13.15
  ([`0bee1a9`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0bee1a936271e95666eb2d9e621bfa7c51612270))

### Documentation

- Auto-sync documentation infrastructure
  ([`795c68f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/795c68f3b36d9009df5b53a40d882673a1905bc2))

- Auto-sync documentation infrastructure
  ([`267820d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/267820d239497ed8c333ed7d64af18334ff0f5ed))

- **plans**: Mark multi-cluster CI phase 1 complete
  ([`3c31aeb`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3c31aeba30d5b5f876ed74e59d5a6be494c243e9))

- **plans**: Note multi-cluster backup schedule rebalancing
  ([`62f0953`](http://gitea.alexlebens.dev/alexlebens/docs/commit/62f095358eecc81160da572d59f9db9eadebe0d5))

- **plans**: Update tofu-buckets trigger description
  ([`013a792`](http://gitea.alexlebens.dev/alexlebens/docs/commit/013a792636ddebf31d903cc2d199039693c52d27))

- **valkey**: Document default tcpSocket health probes
  ([`25ef98a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/25ef98a78c3bd62e8f0774100d44c2d211be619e))

### Features

- Archive plans
  ([`46fd5b5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/46fd5b567f1ea07d8f7f1df5a25576d03951304d))

- **docs**: Add frontmatter-driven archive banner and status badge for completed plans
  ([`5e24297`](http://gitea.alexlebens.dev/alexlebens/docs/commit/5e24297affed7ca34821acdeece9d160fe92aacc))

- **docs**: Support multi-cluster resource extraction and app parity
  ([`2f5e4a5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/2f5e4a5e5c4eeb4989d27aea25175c27b96ea06b))


## v1.88.0 (2026-12-13)

### Documentation

- Auto-sync documentation infrastructure
  ([`a1b6d7c`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a1b6d7c9a5769ec3127eea7575a8cec400a6fad6))

- Auto-sync documentation infrastructure
  ([`1ddb390`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1ddb390df9d07ffd0f65d96fea78872ada879266))

- **bgp**: Note dual-VLAN Cilium tunnel and BGP migration config
  ([`4fa7e83`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4fa7e8384ced07ad2d67a94c39e76d32aa01bb65))

- **cl01tl**: Document ArgoAppConditionWarning and remove psmdb-operator-crds source
  ([`998e8b3`](http://gitea.alexlebens.dev/alexlebens/docs/commit/998e8b36b555d3f44f89ad790a8d734ce976dc79))

- **plans**: Add multi-cluster CI and cross-repo automation plan (INF-125)
  ([`3ad0ca2`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3ad0ca2ad87d9d96ab46070566c0dc45280b3e52))

- **plans**: Install-to-disk PXE for both clusters, drop Omni and Tuppr, add portability roadmap
  ([`5b98797`](http://gitea.alexlebens.dev/alexlebens/docs/commit/5b98797b7907b537ac3f47abe31b8410f97437b0))

- **plans**: Sync self-syncing Talos PXE stack, UniFi VLANs, and rollout order
  ([`f071102`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f07110252082b2f441ffe7151fe2da38dc55b22e))

- **plans**: Sync Talos PXE stack, UniFi VLANs, and rollout order
  ([`37b0dd3`](http://gitea.alexlebens.dev/alexlebens/docs/commit/37b0dd3514f200bac6cd571de98f9ac1d4bf7165))

- **pocket-id-client**: Document client.notes for operator v1.0.0
  ([`ad258e0`](http://gitea.alexlebens.dev/alexlebens/docs/commit/ad258e0e484b3e4469ce3a1d5b5ea7ee480bb8b2))

- **pocket-id-operator**: Sync version to v3.0.0
  ([`ba05170`](http://gitea.alexlebens.dev/alexlebens/docs/commit/ba05170f4a49a51c4dfdd8f5b629508df1bbe701))

- **talos**: Update multi-cluster plan for composable patches
  ([`6217f29`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6217f29e4083a59f3a04afa284b78a26408dfb41))

- **talos**: Update multi-cluster plan for infrastructure monorepo
  ([`1c32bb4`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1c32bb4b44ad40923c69b4857e1261df4a8bc20c))

### Features

- Update docs
  ([`fdc44fe`](http://gitea.alexlebens.dev/alexlebens/docs/commit/fdc44fee3e7a304d3f5c620e45e128f59313b1e1))


## v1.87.1 (2026-12-11)

### Chores

- **deps**: Update dependency ruff to v0.17.7
  ([`db20004`](http://gitea.alexlebens.dev/alexlebens/docs/commit/db2000494cfcf03793026394c6f5a413e59d58dd))

- **deps**: Update dependency uv to v0.13.14
  ([`0cdfdc4`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0cdfdc4508a9541882d56214f86a1277b86ba112))

- **deps**: Update python docker tag to v3.15.3
  ([`a99e277`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a99e277d292e9059d40046517460bc5c37db3d1b))

- **deps**: Update python to v3.15.3
  ([`1152f3b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1152f3bf2403f3d6156ca21613dffdc1c9eb841d))

### Continuous Integration

- Update lock
  ([`10fbe92`](http://gitea.alexlebens.dev/alexlebens/docs/commit/10fbe92aa88f36dc1c31ae2591e9b90d3bf66203))

### Documentation

- Auto-sync documentation infrastructure
  ([`cb4c56a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/cb4c56a3d74fc21bd94c98572d22094b7b35a8ca))

- Auto-sync documentation infrastructure
  ([`78adfba`](http://gitea.alexlebens.dev/alexlebens/docs/commit/78adfbad52a22ea5aaa28a50111b3591d06a3395))


## v1.87.0 (2026-12-11)

### Chores

- **deps**: Update dependency python to v3.15.3
  ([`a5ca783`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a5ca7838d8c3bdec15f639fb0f4e94931994d64c))

- **deps**: Update zensical to v0.1.6
  ([`4b71fc0`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4b71fc03e6f0e2aff53ba52fb43b168d78bf190e))

### Documentation

- Auto-sync documentation infrastructure
  ([`f526e50`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f526e504004835121954f62e72b792f5761fe889))

- Auto-sync documentation infrastructure
  ([`9fdc2b1`](http://gitea.alexlebens.dev/alexlebens/docs/commit/9fdc2b11deb8cecad0794d8217166a2f73b104d1))

- Auto-sync documentation infrastructure
  ([`8ef6e1d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8ef6e1d0402f49df590e59c1509e2d55674685f3))

- **plans**: Add cluster node networks and networking phase to FCOS migration
  ([`46f7136`](http://gitea.alexlebens.dev/alexlebens/docs/commit/46f713636ddd1ad8142b69d89ed0233fb334fe6b))

- **plans**: Align Talos to FCOS migration plan with template and homelab topology
  ([`4aed394`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4aed394e606fb9171c3953c777326915551b221e))

- **plans**: Link Talos to FCOS migration plan with INF-123
  ([`7bb1ef9`](http://gitea.alexlebens.dev/alexlebens/docs/commit/7bb1ef93fe80ef934c20276c7b3d60e7e1096e07))

- **plans**: Record Phase 0/1 completion and cl02fd PXE checkpoint
  ([`a6cbcf4`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a6cbcf4a5b8d9634908dece05bb534d8c52838af))

- **plans**: Rework FCOS migration around cl02fd/cl03fd hub-and-spoke layout
  ([`4ea2921`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4ea29211647cc7c7a03c42bc9ae69e0a5eee3af4))

- **plans**: Sync FCOS render tooling and cl03fd Rook-Ceph/TopoLVM decisions
  ([`4fa4bc8`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4fa4bc838fad9f85e78adb47d941f55fd68eebd6))

- **plans**: Update FCOS migration plan for cl02fd PXE boot
  ([`dcb68de`](http://gitea.alexlebens.dev/alexlebens/docs/commit/dcb68debebbb66f10acd4c14e78171e0cf5549ed))

- **pricebuddy**: Update compute cpu request
  ([`8795183`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8795183d9acafa25c3f4f6678b87b68b0d818bec))

### Features

- Rename
  ([`4b3d89f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4b3d89fd78faf4ffa9fde027eeb493ec02ebf153))


## v1.86.1 (2026-12-08)

### Chores

- **deps**: Lock file maintenance
  ([`bb34631`](http://gitea.alexlebens.dev/alexlebens/docs/commit/bb34631cad6bcd1495dad8114ae1b5082b23d94f))

- **deps**: Update dependency jactionlint to v2.7.1
  ([`f59d64e`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f59d64e7eac9239f95a5d62029b3a4fb2b32ffae))

### Documentation

- Auto-sync documentation infrastructure
  ([`6c32cff`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6c32cff0f924f6f8bb30c8d40005a99d56c83e35))

- Auto-sync documentation infrastructure
  ([`2473067`](http://gitea.alexlebens.dev/alexlebens/docs/commit/247306726e6d28adb0e5640bdb4441a3e39d0129))

- Auto-sync documentation infrastructure
  ([`77762b7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/77762b74009728f94580a4f6817dd823ede4ccd0))

- **agents**: Update guidelines and docs-authoring skill for dev container
  ([`c772cb0`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c772cb0ad15584a27fd2ca7103222a41208a2fae))

- **argocd**: Note disabled built-in admin account
  ([`ad43995`](http://gitea.alexlebens.dev/alexlebens/docs/commit/ad439952e892cc9874b39ca1f22c049e40eee265))

- **cl01tl**: Document Kargo bootstrap, pruning, and common-helpers 1.4.0
  ([`3316d6f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3316d6ffd360e7e27f5538168dbc24deede1fde9))

- **cl01tl**: Sync common-helpers source links for core charts
  ([`fe51ed0`](http://gitea.alexlebens.dev/alexlebens/docs/commit/fe51ed09ee3e1be0c8408f00fe8807c7830cbb5f))

- **kargo**: Document blobless sparse git-clone configuration
  ([`e2e5533`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e2e5533f3c9e009ec108c06da3ee435d47a2a145))

- **kargo**: Document cilium, coredns, and jellyfin no-sync stages
  ([`044820e`](http://gitea.alexlebens.dev/alexlebens/docs/commit/044820e09be453a5b99c85f47c577e7b2339493c))

- **kargo**: Document PrometheusRule alerts
  ([`cdd4591`](http://gitea.alexlebens.dev/alexlebens/docs/commit/cdd4591eaa5bf01454a9a2fb1b1c3134af1d744f))

- **kargo**: Generalize cl01tl stage onboarding notes
  ([`7840956`](http://gitea.alexlebens.dev/alexlebens/docs/commit/7840956289b03f2578dca019694b2dcb7f736230))

- **kargo**: Update scoped gitea bot token path
  ([`0dafade`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0dafadec1ac2a78b9133934873b4a16f688afdb9))

- **kargo,common-helpers**: Document common-helpers Kargo Warehouse and Stage provisioning
  ([`dbd7144`](http://gitea.alexlebens.dev/alexlebens/docs/commit/dbd7144d6e5a6b9edd192837fcd117d3fd8e6885))

- **kargo,workflows**: Document blobless sparse clones and prune-branches workflow
  ([`81bf9f5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/81bf9f5109499c9e272bef4389add90cd66019fc))

- **talos**: Document agent-readonly RBAC
  ([`c272f5e`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c272f5e5bac30766d0185ace0790fdeae0117b98))

- **version-checker**: Update GHCR OpenBao secret path
  ([`131ba7c`](http://gitea.alexlebens.dev/alexlebens/docs/commit/131ba7c2de644b6ee3f97b711549371e401ce68e))

- **workflows**: Document sync-kargo-api-versions PR and schedule triggers
  ([`502d740`](http://gitea.alexlebens.dev/alexlebens/docs/commit/502d740329a1518897e820f781f983d279eeaefb))

- **workflows**: Document sync-kargo-api-versions scheduled workflow
  ([`e71b179`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e71b179754ed2c52ac4d42bbc002f28b0bdb02c0))


## v1.86.0 (2026-12-06)

### Documentation

- Auto-sync documentation infrastructure
  ([`c1fc136`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c1fc136da13a6fe828bc6ae2ebfc9fd57d5128b5))

- **ha**: Document Pocket ID HA hardening and singleton pre-eviction
  ([`3e24885`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3e2488592de1c5d52d5d20f4af42c3644150c980))

- **ha**: Mark Argo CD HA and argocd-valkey Sentinel+HAProxy complete
  ([`a9b511e`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a9b511eb39102229ca6900b353007feff03d3968))

- **ha**: Mark CloudNativePG operator HA complete
  ([`99da592`](http://gitea.alexlebens.dev/alexlebens/docs/commit/99da5922f464d642b94206c02d635d05d4bc3eb2))

- **ha**: Mark CoreDNS and Blocky/PowerDNS HA complete
  ([`511aedf`](http://gitea.alexlebens.dev/alexlebens/docs/commit/511aedfa4a7d80863bd0df881beeaf5d7f88264a))

- **ha**: Mark External Secrets HA complete
  ([`4dd70a5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4dd70a52945bbee84612ba323aa4a917a50b365d))

- **ha**: Mark Harbor HA and harbor-valkey Sentinel+HAProxy complete
  ([`67b26d1`](http://gitea.alexlebens.dev/alexlebens/docs/commit/67b26d1212d7bbae5def0176e8b198371249c9e1))

- **ha**: Mark ntfy HA hardening complete
  ([`4ee620f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4ee620f6d516c9a59112e845d7e8fbaae24e7095))

- **ha**: Mark OpenBao HA complete
  ([`d690930`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d690930bab8eb4454f3b8a9ac2db6899b8bf8602))

- **ha**: Mark Rook-Ceph HA complete
  ([`8c00557`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8c00557e1dbe080c1567b35a1b2e02fb4d3bbb9e))

- **ha**: Mark Vaultwarden HA hardening complete
  ([`c63ae73`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c63ae730a562db6553d8220c09d450659d6f89cf))

- **kargo**: Add kargo application documentation
  ([`5325c32`](http://gitea.alexlebens.dev/alexlebens/docs/commit/5325c3231e90f4d404cdf1073eab414079088311))

- **kargo**: Document cl01tl project and pilot promotion pipeline
  ([`86e128b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/86e128b54d58c5a74127b5d1a44f650d3c3192c2))

- **kargo**: Document direct-push promotion and autoPromote gating
  ([`a1b3c46`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a1b3c4666b7040b71447a19862b4af32e97ccab4))

- **kargo**: Document webhook-driven warehouse discovery
  ([`d317589`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d31758959d9b4c6497de96f3e0f7240197eec129))

- **kargo**: Sync kargo sources after pocket-id-client subchart adoption
  ([`6a9adef`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6a9adef268502d09a250d981ca5047118fc54432))

- **pocket-id-client**: Document client.isPublic option
  ([`8a58330`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8a583304d042dd51f656d739df8fa9bbc588c070))

### Features

- Update lock
  ([`f95dbb5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f95dbb5a40de053a59558cffc8e0dee6c02b40fe))


## v1.85.0 (2026-12-06)

### Chores

- **deps**: Update dependency uv to v0.13.13
  ([`4fa6e3d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4fa6e3dff6dd22d4a2d53af07908cd9cf07d1e76))

### Documentation

- Auto-sync documentation infrastructure
  ([`a2483e0`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a2483e0922ee2f732ae01fbe1cdfcd2bd49a3e63))

- Auto-sync documentation infrastructure
  ([`fa8806d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/fa8806d08a3f1ebc55cfd9a182fbc9c2f2ca49e7))

- Auto-sync documentation infrastructure
  ([`1937cdc`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1937cdcf0d0108cd5f918d69bc474f2733e559ba))

- Auto-sync documentation infrastructure
  ([`2fea53e`](http://gitea.alexlebens.dev/alexlebens/docs/commit/2fea53e3bc2bb1f47f603c48279906619be586b5))

- **cilium**: Document transparent IPsec encryption
  ([`43c0a1b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/43c0a1b9dccac7710f78897168c951c39b2f3e6b))

- **cilium**: Document WireGuard transparent encryption and PQC roadmap
  ([`30fca14`](http://gitea.alexlebens.dev/alexlebens/docs/commit/30fca14ecd27d2d48037a1791ee31ad14e5b2bab))

- **cloudnative-pg**: Document WAL divergence auto-remediation
  ([`2594bc4`](http://gitea.alexlebens.dev/alexlebens/docs/commit/2594bc422687bb9b0c78d0339b803159f78525a4))

- **komodo,pqc**: Document ephemeral CI SSH certs and PQ age key
  ([`23d13d2`](http://gitea.alexlebens.dev/alexlebens/docs/commit/23d13d2881fadebb1714ead75ee06ac3ae612432))

- **openbao**: Document internal TLS 1.3 and cert-manager CA
  ([`58709e7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/58709e7347a4cba12896395007a04d450a4d425b))

- **pqc**: Add upstream watchlist and finalize SSH rotation status
  ([`4815c66`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4815c669f579e1c48e4615b6851735ea9b4a55a5))

- **pqc**: Add upstream watchlist and future hardening addendum
  ([`1f98c97`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1f98c97c460ab918104c043fec92cca035f020e7))

- **pqc**: Clarify Cilium IPsec two-stage rollout and keyFile config
  ([`b1a0dc3`](http://gitea.alexlebens.dev/alexlebens/docs/commit/b1a0dc35927995508ba6f710204fb5b1be89a07a))

- **pqc**: Complete Step 5 backup entropy audit and VolSync 256-bit rotation
  ([`4265e90`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4265e90105ade49fb2d3d9608e4888202d2b65b3))

- **pqc**: Document Tailscale v1.106+ ML-KEM-768 hybrid PQ support
  ([`204142f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/204142f54b3c7b4d7f0cff28bdd7d0c440c92537))

- **pqc**: Mark Traefik TLS and Cilium WireGuard steps complete
  ([`5d07c09`](http://gitea.alexlebens.dev/alexlebens/docs/commit/5d07c09bf004f6e0ed1ed83969407b1e9f2a13eb))

- **pqc**: Migrate SSH keys to ECDSA-521 and mark Step 4 complete
  ([`fe75442`](http://gitea.alexlebens.dev/alexlebens/docs/commit/fe754429e2d245330d657baedc6c7b4b9cc325e3))

- **pqc**: Note Rook-Ceph msgr2 encryption history and kernel 7.0+ aes256k dependency
  ([`0f6866a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0f6866a77d8ae9471ec536963c48466688c818fc))

- **pqc**: Record ps09rp Debian 13 upgrade
  ([`34dd831`](http://gitea.alexlebens.dev/alexlebens/docs/commit/34dd831770f94300d7d0529bd9d8b7704e06b13b))

- **pqc**: Record ps10rp Debian 13 upgrade
  ([`cb25846`](http://gitea.alexlebens.dev/alexlebens/docs/commit/cb25846e9907c02e3747cbb9c9738225e5157eef))

- **pqc**: Record Tailscale 1.106.4 and ps08rp Debian 13 upgrades
  ([`c3b3d54`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c3b3d54d1b386b2301bfab41218780ba91ab1f01))

- **pqc**: Update Traefik TLSOption curves and mark OpenBao TLS complete
  ([`a078e8a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a078e8a9481c8ab311757da502bcbb36329ac2da))

- **shelly-plug**: Document TraefikService and ExternalName HTTPRoute backing
  ([`0613ce7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0613ce70c7486f8e140267942084c9e2190538ad))

- **tailscale-operator**: Document 10.234.0.0/24 advertised subnet route
  ([`630b1bd`](http://gitea.alexlebens.dev/alexlebens/docs/commit/630b1bdcf33cc01065ec383dcb8dfcad1b8fbdfe))

- **traefik**: Document default TLS 1.3 and X25519MLKEM768 TLSOption
  ([`d0026ad`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d0026ad8e55fa1f8a193a47faab3694ff4352c28))

- **traefik**: Update TLSOption curvePreferences to SecP384r1MLKEM1024
  ([`5fe31ef`](http://gitea.alexlebens.dev/alexlebens/docs/commit/5fe31ef9d83e066bf6034545602e871aa22348d3))

### Features

- Update external routing to Gateway API HTTPRoutes
  ([`4a8f345`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4a8f345be11c944b66e18edc5f04ebda3999d62e))


## v1.84.0 (2026-12-04)

### Documentation

- Auto-sync documentation infrastructure
  ([`f5f7176`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f5f717615546671a06bf34bef7453efcbbb5804c))

### Features

- Anchor on week start
  ([`6bba883`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6bba883c468dd2a8d68b1e7dfb73a7bf31c7ac4b))

- Anchor to a fixed time to generate schedules
  ([`eb5b4a3`](http://gitea.alexlebens.dev/alexlebens/docs/commit/eb5b4a3bcf9239e130819f6a103bd3e6d2a6d8c3))

- Deterministic sorting
  ([`f35ad01`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f35ad0196dd7a24e1a5608360c486e16e6cf745d))

- Remove icalendar generation
  ([`bc4bb2a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/bc4bb2a39b713b13cef633096b702bb852ce6a8c))


## v1.83.0 (2026-12-04)

### Documentation

- Auto-sync documentation infrastructure
  ([`e6f20e0`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e6f20e0a49c9b4d3ac13f9797927d53a8d883b9c))

### Features

- Add bootstrapping overview
  ([`874494d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/874494d273360dee2e90e006157e6bfcd3dc04c1))

- Add planning doc for cl02tl
  ([`3c7ac18`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3c7ac18806e3ca02360074e36c04913032fc0b2b))


## v1.82.0 (2026-12-04)

### Documentation

- Auto-sync documentation infrastructure
  ([`ab7cdab`](http://gitea.alexlebens.dev/alexlebens/docs/commit/ab7cdab215505b4b0cf73bc75151eaf8583ad7eb))

- Auto-sync documentation infrastructure
  ([`efb5066`](http://gitea.alexlebens.dev/alexlebens/docs/commit/efb506602239a0a851a79ede6aca0b02ce78922c))

### Features

- Rebsae
  ([`bd96f2c`](http://gitea.alexlebens.dev/alexlebens/docs/commit/bd96f2c84e2f40459a8453c5bb113afed8d0e772))

- Update config
  ([`687c23c`](http://gitea.alexlebens.dev/alexlebens/docs/commit/687c23c571901f39e366eeb567d286f7bfb62db1))

- Update docs for media
  ([`9b5be37`](http://gitea.alexlebens.dev/alexlebens/docs/commit/9b5be379e0533f428842efd71a9df0937fe8e73f))

- Update docs for new control plane nuc
  ([`60655ac`](http://gitea.alexlebens.dev/alexlebens/docs/commit/60655aca3f6a35f74114df9a53dc1496aa1a2da1))

- Update endpoints
  ([`f474f1a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f474f1ac9e54175e032937ad281378f807813cde))


## v1.81.0 (2026-12-03)

### Chores

- **deps**: Lock file maintenance
  ([`8b8f25f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8b8f25ffd6234c2ca3033b424e1d142bfdfe6ac1))

- **deps**: Update dependency jactionlint to v2.7.0
  ([`5e3d2cd`](http://gitea.alexlebens.dev/alexlebens/docs/commit/5e3d2cdc68a57d536947925c958f02fdf79efd24))

- **deps**: Update dependency prettier to v3.10.2
  ([`6f92b6c`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6f92b6cf77478193bc36d614e9fca03ec6f10503))

- **deps**: Update dependency shellcheck to v0.12.0
  ([`9eaee0f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/9eaee0f3290265cf683da8c5dce516a4aeeaf381))

- **deps**: Update dependency trivy to v0.77.0
  ([`51bb34e`](http://gitea.alexlebens.dev/alexlebens/docs/commit/51bb34ebf6874efcdf454fbfd60ce16cd4856138))

- **deps**: Update dependency uv to v0.13.12
  ([`fc70a33`](http://gitea.alexlebens.dev/alexlebens/docs/commit/fc70a3303d518b279d2b2435ab4b5da5128ba19c))

- **deps**: Update zensical to v0.1.5
  ([`60d0a37`](http://gitea.alexlebens.dev/alexlebens/docs/commit/60d0a37ef208b5bc8c4efea77cd8d9be9a8bcc98))

### Documentation

- Auto-sync documentation infrastructure
  ([`fa91793`](http://gitea.alexlebens.dev/alexlebens/docs/commit/fa91793128e14fc413e996cece93a789421e6370))

- Auto-sync documentation infrastructure
  ([`9459662`](http://gitea.alexlebens.dev/alexlebens/docs/commit/9459662750fb6cf232e5e19e0f17cf4e622169a1))

- Auto-sync documentation infrastructure
  ([`cd1372b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/cd1372b9364cfda83391138da9372c695335376c))

- Auto-sync documentation infrastructure
  ([`7dd284f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/7dd284f3919a4a1aad723e6955735c7fa722985b))

- Auto-sync documentation infrastructure
  ([`7f9d297`](http://gitea.alexlebens.dev/alexlebens/docs/commit/7f9d2974d36c067c4fce3c3279ae29cdba53c16b))

- Auto-sync documentation infrastructure
  ([`f0786fc`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f0786fcdecfc01e75bc0f0b7fbf040e150191c5e))

- Auto-sync documentation infrastructure
  ([`f7d2362`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f7d2362817c9559973863b82559d3444de76cfb8))

### Features

- Add admin and read keys for cs01bb
  ([`a7e87ac`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a7e87acf80b5a204880c73ca2edd6bafb44d6b6a))

- Add generic garage rules
  ([`3a80a22`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3a80a229ca5782b61d9c55eaaf443c1e97171b70))

- Add host updates
  ([`755df4f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/755df4f9630bba98a961e0f324c8941a95686324))

- Add job to prune cache
  ([`a44f750`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a44f750b2fe360ec1cb9436fb5bbb7dedbd30b9d))

- Add multi cluster plan for config
  ([`d6af303`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d6af30311f0378f69201e33e7a5d34a1bdc2cf1f))

- Add plans
  ([`1d9085c`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1d9085cc36b650708b94a56d4e9fa0d42284efae))

- Add post quantum planning doc
  ([`79ba515`](http://gitea.alexlebens.dev/alexlebens/docs/commit/79ba515a20a5da5572c4734b865700a8e47a5d11))

- Add renovate ai workflow plan
  ([`33dc0f2`](http://gitea.alexlebens.dev/alexlebens/docs/commit/33dc0f231c897c08dd5ecce5efe18f7df5d9abcd))

- Add triage with homlesgpt
  ([`6917082`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6917082c3bd63de157dc25b2911dd0a6ad0ec222))

- Integrate with kaneo
  ([`06f4ee4`](http://gitea.alexlebens.dev/alexlebens/docs/commit/06f4ee4cdc66df6b5c6391ee0e5606217e757b66))

- Refactor to remove old key paths
  ([`0b08d35`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0b08d35de93eee2f3ff532cad59b2f4b2b28ad44))

- Refactor to use new config structure in bao
  ([`a339fba`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a339fba3cf3cd3d451f225b5dfc71c3bafa6ed78))

- Remove some apps
  ([`956946d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/956946d1f1af1b5c6522fa952431d19f0752fdd9))

- Update configuration of garage on ps02sn
  ([`4f8934a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4f8934a8634792f041045722b9c4e80d97599656))


## v1.80.0 (2026-11-29)

### Documentation

- Auto-sync documentation infrastructure
  ([`19e647e`](http://gitea.alexlebens.dev/alexlebens/docs/commit/19e647ee467734ac5d8245e37ff2939217543c4b))

- Auto-sync documentation infrastructure
  ([`e919fc5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e919fc5061ce7d2d3b7c089e36225c2501f83c60))

- Auto-sync documentation infrastructure
  ([`741b001`](http://gitea.alexlebens.dev/alexlebens/docs/commit/741b0014ac01cd600094b6803cf3ded4ae30ccf8))

- Auto-sync documentation infrastructure
  ([`245f418`](http://gitea.alexlebens.dev/alexlebens/docs/commit/245f418d8da16c4b2990517de6709c54d3e84b39))

### Features

- Bump version
  ([`7995445`](http://gitea.alexlebens.dev/alexlebens/docs/commit/79954456aa3ddfd0a4f2fd09a48e1cf998193fb0))

- Refactor to use new config structure in bao
  ([`66434b9`](http://gitea.alexlebens.dev/alexlebens/docs/commit/66434b99280817c1eae873fa1216ce01ee0c5a9c))

- Refactor to use new config structure in bao for s3 chart
  ([`e03aa08`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e03aa08a995dc45cdea2f2313537e30540e480b7))

- Tofu interacts with bao directly for secrets instead of injection script
  ([`dece129`](http://gitea.alexlebens.dev/alexlebens/docs/commit/dece12950b5fd36cdf7b2ca6032961a7c9ea2293))


## v1.79.0 (2026-11-28)

### Chores

- **deps**: Update dependency uv to v0.13.10
  ([`6ec3873`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6ec387312b1501962829b0f7b908a194b805a598))

- **deps**: Update ghcr.io/renovatebot/renovate docker tag to v45
  ([`da29ff5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/da29ff5ead9fd7f67dedef0ed8bc16f7e4698452))

- **deps**: Update zensical to v0.1.4
  ([`2cbfc19`](http://gitea.alexlebens.dev/alexlebens/docs/commit/2cbfc194c63f8d683475e1c7c59463c458e59f5f))

### Documentation

- Auto-sync documentation infrastructure
  ([`af308ee`](http://gitea.alexlebens.dev/alexlebens/docs/commit/af308eed31e696d38af4458a4f3cc688c453bab8))

- Auto-sync documentation infrastructure
  ([`5ea0d5b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/5ea0d5bc543d1bc11837d4fb604957bca34b78b6))

- Auto-sync documentation infrastructure
  ([`d7429e7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d7429e75c893cb5de8abb9de090aa0d850c03559))

- Auto-sync documentation infrastructure
  ([`63c14d1`](http://gitea.alexlebens.dev/alexlebens/docs/commit/63c14d1c02d5b8d77b330fa75cd25d1113daac77))

### Features

- Promote cnpg off node
  ([`3ff6efb`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3ff6efb427e1a6e64093ec2bba5fdc6fea8069c8))

- Remove volsync
  ([`8c5becc`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8c5beccef8a771e7f4b8eefd85a6745f59ba8c73))

- Update docs
  ([`c126360`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c126360f51f6d738d6128a966bec10d3fe1defaf))

- Update docs
  ([`77b9877`](http://gitea.alexlebens.dev/alexlebens/docs/commit/77b98776e03f0c750e2e58ccf7e84df63da3ab1f))


## v1.78.0 (2026-11-24)

### Chores

- **deps**: Lock file maintenance
  ([`b4126a5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/b4126a50c0c06281073037d2ea3bd2b5ec871343))

### Documentation

- Auto-sync documentation infrastructure
  ([`90db95f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/90db95fdee6e5bfbf06d2244a746c48a31694f67))

- Auto-sync documentation infrastructure
  ([`1dfe55c`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1dfe55c93e26b485e96053490b1c693141876456))

- Auto-sync documentation infrastructure
  ([`e38d315`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e38d31559aedea4d35f49140e5da5edc7283d25a))

### Features

- Add oidc
  ([`1766079`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1766079c991a21443cbe18e6ee4ae729ff6cb290))

- Add plannig doc on HA
  ([`0cc7ddf`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0cc7ddfb9536b34af1b198bc6b5be5f75137f1fb))

- Update ref
  ([`72cf45a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/72cf45aff9b62047c62fffa5b1909e9273c6ae54))

- Update version checker
  ([`e7576b5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e7576b5b60bc8d67f76038a027b9402d4a463a05))


## v1.77.0 (2026-11-22)

### Chores

- **deps**: Update dependency pyyaml to v6.0.4
  ([`090a728`](http://gitea.alexlebens.dev/alexlebens/docs/commit/090a728c7a3b10293742669c136e9dde847ceab7))

### Documentation

- Auto-sync documentation infrastructure
  ([`135ce06`](http://gitea.alexlebens.dev/alexlebens/docs/commit/135ce0687614ae32c9ae63014f6a9d164f2a3af1))

- Auto-sync documentation infrastructure
  ([`122e677`](http://gitea.alexlebens.dev/alexlebens/docs/commit/122e67776e68fad3aae9a140158337df05ad73bd))

- Auto-sync documentation infrastructure
  ([`575d7da`](http://gitea.alexlebens.dev/alexlebens/docs/commit/575d7da830e9c035e9aa80893256a0bc08c06f95))

### Features

- Add persistance
  ([`76fecbe`](http://gitea.alexlebens.dev/alexlebens/docs/commit/76fecbe90a5c2faadc430b02f6a10d68ce24f3df))

- Add posterizarr, balance schedules
  ([`70b2992`](http://gitea.alexlebens.dev/alexlebens/docs/commit/70b2992bd00923cb74416a1d9ceb43c174993f16))

- Add synology snmp
  ([`cc5717e`](http://gitea.alexlebens.dev/alexlebens/docs/commit/cc5717e2e0b17d1d38027ac5594d99735ce7266a))

- Change polling and frequency to 24 hour
  ([`d476bb0`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d476bb0d09c30e62e7ec847c511137b2c7346936))

- Update vc
  ([`f85e664`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f85e664c96c1bc63902f36073de49680e9382e6e))


## v1.76.0 (2026-11-20)

### Chores

- **deps**: Lock file maintenance
  ([`377b692`](http://gitea.alexlebens.dev/alexlebens/docs/commit/377b6927190fed28a5d6877da1cb01f53d66c155))

- **deps**: Update dependency ruff to v0.17.6
  ([`0276fbb`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0276fbbe9b14a76a3cfb1dc7bb1cf70ef52d7318))

- **deps**: Update dependency uv to v0.13.9
  ([`1217046`](http://gitea.alexlebens.dev/alexlebens/docs/commit/12170465643e5aacc6499ce604e7ffaa3665dcb3))

- **deps**: Update zensical to v0.1.2
  ([`bfc8338`](http://gitea.alexlebens.dev/alexlebens/docs/commit/bfc83380c3e9c9d79d264704daec1cba0b5d1c40))

- **deps**: Update zensical to v0.1.3
  ([`e45178e`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e45178e4d0b1822555742e3886856c16f4e3d42d))

### Continuous Integration

- Group zensical deps
  ([`9e6edd3`](http://gitea.alexlebens.dev/alexlebens/docs/commit/9e6edd34d78aa8157a976571035d4d2b97be6f99))

- Group zensical deps
  ([`6d03e57`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6d03e574086609eb449c897e1865f6c416b979ee))

### Documentation

- Auto-sync documentation infrastructure
  ([`371a69d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/371a69dccd7ef7092824c22ff716d3a86a62c361))

- Auto-sync documentation infrastructure
  ([`83e4e38`](http://gitea.alexlebens.dev/alexlebens/docs/commit/83e4e381cff23f25f1c1df9a3e691a5b3d8079a0))

- Auto-sync documentation infrastructure
  ([`40dce40`](http://gitea.alexlebens.dev/alexlebens/docs/commit/40dce40ce12ea64a6bcf0b907de3df8868c65a5e))

- Auto-sync documentation infrastructure
  ([`cfc7bf1`](http://gitea.alexlebens.dev/alexlebens/docs/commit/cfc7bf18db68922207d565d176a158dfcf615ed7))

- Auto-sync documentation infrastructure
  ([`27c5f6d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/27c5f6d24c7e2da02beba1b0a5814cc082392b2f))

### Features

- Add concurrency tune
  ([`9536d8a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/9536d8a9adec560c98c3a941ce46e9d41414e495))

- Add dashboards
  ([`e12e08c`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e12e08c39ff56c6beeaa1f9e6632ed9bbaa422d4))

- Add docs on ps10rp storage config
  ([`adafb5e`](http://gitea.alexlebens.dev/alexlebens/docs/commit/adafb5eb87f8f022f6f66c00bc9b1d80d385871e))

- Add job ops
  ([`eb893e3`](http://gitea.alexlebens.dev/alexlebens/docs/commit/eb893e3fd98c84a21739b72fcb81a90dcbec6773))

- Add pricebuddy
  ([`769018b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/769018b1b8b47562f346343ced526ef2dcddf36b))

- Add sync sidecar
  ([`74c8e68`](http://gitea.alexlebens.dev/alexlebens/docs/commit/74c8e682e3a62d0540c9885b878fe2018ac0e1dc))

- Adjust media sound
  ([`4f1f780`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4f1f780f36d398800127ea66b6a2fea1ee92e7ae))

- Adjust media sound
  ([`9e0dac0`](http://gitea.alexlebens.dev/alexlebens/docs/commit/9e0dac0440adf71dd98b16e2662f245453132744))

- Adjust retention
  ([`92c716d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/92c716d0b4ba34f2bb9b040b8b347eaf355dcda8))

- Adjust retention
  ([`8cce809`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8cce809e8aea2eb9dd1d1aa3771547d481bb0f78))

- Docs for inheritedAnnotations
  ([`4908078`](http://gitea.alexlebens.dev/alexlebens/docs/commit/490807821a80bec65af0e83582dd6d88bd7f408e))

- Document ClusterImageCatalog, rollout delay, and remediator hardening
  ([`358acde`](http://gitea.alexlebens.dev/alexlebens/docs/commit/358acde1f3889ffe08060b1b0a576fdcff50c769))

- Document postgres-cluster v9.0.0 features
  ([`e789b91`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e789b914c3346fd764de9960d9b7925f4837a9d3))

- Rebase
  ([`648181b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/648181b2411a3ca1e784567f477555fd2d00c83a))

- Remove s3
  ([`c02f3f4`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c02f3f434d2ca055ded6cf49da0cc0fc83cf9445))

- Throttle and stagger actions
  ([`0b5aa34`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0b5aa3465e45290d3adef1da67aa35f2c160ed20))

- Update
  ([`2e1d2cd`](http://gitea.alexlebens.dev/alexlebens/docs/commit/2e1d2cd1b1095bec1ca1e5d2d38ac97081091762))

- Update chart
  ([`334f298`](http://gitea.alexlebens.dev/alexlebens/docs/commit/334f2984a349d28f383e97e146be7f4f7efdb402))

- Update docs
  ([`0c3de3a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0c3de3a4fab3344ce2e27fe60922382118ffcaaf))

- Update docs
  ([`9864624`](http://gitea.alexlebens.dev/alexlebens/docs/commit/986462456e20787bd034f58b2c687635a68e7a78))

- Update docs
  ([`05898e5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/05898e5174330f10ea2fc6f9ec14ec585b7dae85))

- Update dsahboard
  ([`5d5b44b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/5d5b44b052ef13aa7bd57210c31fd93983e1a7b5))

- Update for oidc
  ([`ec2b2d2`](http://gitea.alexlebens.dev/alexlebens/docs/commit/ec2b2d2489b564dbe2c82864f11f3580c6224c10))

- Update for supported extension handling
  ([`bbf9c43`](http://gitea.alexlebens.dev/alexlebens/docs/commit/bbf9c4372055747c7c75768a67be95204d0ff39c))

- Update loki to remove A bucket
  ([`d11fbf7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d11fbf7c3f20933e47c15c76abee3ea77379b6c0))

- Update ref to common-helper
  ([`f0d2c9f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f0d2c9f4eb8e18da7bed5cb40ca77b2090fde4a5))

- Update ref to dashboards
  ([`62a98c8`](http://gitea.alexlebens.dev/alexlebens/docs/commit/62a98c8fce31b569065d3e98dcf5375822f6d19e))

- Update schedules
  ([`95fa57b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/95fa57bfdd38aae82a2aba23af9922a9318437c3))

- Update sync time
  ([`d7c6514`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d7c65142658c183fc3109529557d20592a9f55a0))

- Update version checker
  ([`05f35ef`](http://gitea.alexlebens.dev/alexlebens/docs/commit/05f35ef0a57a1cfbac7b9ce199bb57d83c6798fe))

- Use podmonitor to scrape metrics
  ([`9726fb3`](http://gitea.alexlebens.dev/alexlebens/docs/commit/9726fb3e725a4e0844c64554e240eed274c4b02d))


## v1.75.0 (2026-11-16)

### Documentation

- Auto-sync documentation infrastructure
  ([`e2a76a5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e2a76a5d3c94bd35caf1502587293510b81244c6))

- Auto-sync documentation infrastructure
  ([`355efcf`](http://gitea.alexlebens.dev/alexlebens/docs/commit/355efcf4b3bb54eaf5b2a1e2e05323d673a7c1a7))

### Features

- Add picpeak
  ([`2bd9f91`](http://gitea.alexlebens.dev/alexlebens/docs/commit/2bd9f91d0a65c18f0135163b8ac7cb6ae20fffe2))

- Archive pigallery
  ([`059ba1e`](http://gitea.alexlebens.dev/alexlebens/docs/commit/059ba1e65e08ebfbb48d8fe0e471faa9df97eb6d))

- Rebase
  ([`22431a8`](http://gitea.alexlebens.dev/alexlebens/docs/commit/22431a8bf5192ad03db93e9814a1081d47dd9578))

- Update docs
  ([`66d6968`](http://gitea.alexlebens.dev/alexlebens/docs/commit/66d6968494a2046078ea3ed6ceeb951c00702023))

- Update docs
  ([`3e93507`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3e93507170621e9b930d14b2b141f420a14db169))

- Update lock
  ([`637aa84`](http://gitea.alexlebens.dev/alexlebens/docs/commit/637aa848c56b82fa3a2e725448e5e92d6e9ed152))


## v1.74.0 (2026-11-15)

### Documentation

- Auto-sync documentation infrastructure
  ([`2201b09`](http://gitea.alexlebens.dev/alexlebens/docs/commit/2201b09a12645301a40c0ef6cabc78a4a5128189))

- Auto-sync documentation infrastructure
  ([`266e0d8`](http://gitea.alexlebens.dev/alexlebens/docs/commit/266e0d8e3d82cba9cafadc647ee46e51ce2ad72a))

### Features

- Update docs for mcp servers
  ([`eeb364b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/eeb364b450357c7481a7c9295f8f6d77f3213d5d))


## v1.73.0 (2026-11-14)

### Documentation

- Auto-sync documentation infrastructure
  ([`371f937`](http://gitea.alexlebens.dev/alexlebens/docs/commit/371f937c3382fc502758acfcd42d3c335af95eb7))

- Auto-sync documentation infrastructure
  ([`e4f34fd`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e4f34fd449c6aff641086e077fa654ef5665b527))

### Features

- Add docs on mise
  ([`dab8c87`](http://gitea.alexlebens.dev/alexlebens/docs/commit/dab8c874a9f5caec14dfd16a5a28d65ba3569d8d))

- Prune interval below target time
  ([`aacba14`](http://gitea.alexlebens.dev/alexlebens/docs/commit/aacba14391e6ae2fa47c70cb3615730c14cb1188))

- Update docs for mcp servers
  ([`0434fbb`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0434fbbe7540d8fa81c2dceda032fda6fb34c2c7))


## v1.72.0 (2026-11-13)

### Documentation

- Auto-sync documentation infrastructure
  ([`5b54610`](http://gitea.alexlebens.dev/alexlebens/docs/commit/5b54610f03e3c0f3637a093636d2f3b3074885ec))

- Auto-sync documentation infrastructure
  ([`d013776`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d01377662177ffdb40de2dadeeb78d9f7d5fad86))

- Auto-sync documentation infrastructure
  ([`9afe37e`](http://gitea.alexlebens.dev/alexlebens/docs/commit/9afe37e0ebb512d4df32236c17245b496f3a0c07))

### Features

- Allow mise to serve locally
  ([`35dd64c`](http://gitea.alexlebens.dev/alexlebens/docs/commit/35dd64c386700f975e0dc80f056b0801bede887e))

- Serve with caddy
  ([`6b4a789`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6b4a78949d4450d4314f1114dd7fc4beba09c525))


## v1.71.0 (2026-11-13)

### Chores

- **deps**: Update azure/k8s-set-context action to v5.0.2
  ([`a7721b7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a7721b79ec45f213da78161e61b318d5fda4b2d5))

- **deps**: Update dependency jactionlint to v2.6.0
  ([`96adf15`](http://gitea.alexlebens.dev/alexlebens/docs/commit/96adf151b7aa9571637c3d2c177b858a6975740f))

- **deps**: Update dependency prettier to v3.10.1
  ([`e248fef`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e248fef3ca526156779036418706beded39989a8))

- **deps**: Update dependency ruff to v0.17.5
  ([`09cb6a9`](http://gitea.alexlebens.dev/alexlebens/docs/commit/09cb6a9a6877bf47a834e7628519e2edf6cd1ee8))

- **deps**: Update dependency uv to v0.13.8
  ([`2bcecf7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/2bcecf73baff0fd7662485d14f3651c2ea1d7254))

- **deps**: Update dependency zensical to v0.1.1
  ([`c5dd4c4`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c5dd4c4473ae9a66a1c8f769cea72d3d64d370c8))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.1.1
  ([`56e6145`](http://gitea.alexlebens.dev/alexlebens/docs/commit/56e614518968f1513567d631f9ebdbaa01fa97c0))

### Continuous Integration

- Replace action lint with jactionlint
  ([`e75a630`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e75a6302adee88f3730d3feb008319ce0cc79ec5))

- Replace builtin with actions
  ([`1d14b37`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1d14b376589ee2c03fee0c12f5e3a7d5be2262e6))

- Replace with jactionlint
  ([`c2abc4f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c2abc4fba7426c9b5d4f57955521ed935566421f))

### Documentation

- Auto-sync documentation infrastructure
  ([`2da00c6`](http://gitea.alexlebens.dev/alexlebens/docs/commit/2da00c607f7b5a991a153b2f8b61e67e17ec371b))

- Auto-sync documentation infrastructure
  ([`f1ff30a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f1ff30a1b33c17a428c3e5f08ed9ac9fa9f0a8ee))

- Auto-sync documentation infrastructure
  ([`9f82baf`](http://gitea.alexlebens.dev/alexlebens/docs/commit/9f82baf25611b9137a9344352f404e6ef24f25a9))

- Auto-sync documentation infrastructure
  ([`8bab00d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8bab00d9f0a3601836206592f064f1cce721b7af))

### Features

- Add pd05wd to perihpery management
  ([`22c1912`](http://gitea.alexlebens.dev/alexlebens/docs/commit/22c191270f50632ca55403a72d40a3d5a62002b4))

- Add workflow dispatch
  ([`7d17607`](http://gitea.alexlebens.dev/alexlebens/docs/commit/7d1760790b782912649d6fcdf727a5da44b83066))

- Cache for tofu
  ([`4371419`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4371419249c11b25c3c2997926ea819deb8b83d4))

- Disable host legacy routing
  ([`1170222`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1170222ffbd18d8ab59d5f23fb5b1f9bea60488f))

- Disable tproxy
  ([`e1abefc`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e1abefc24827789b1299217c2f3c98cfde98b9cc))

- Update docs
  ([`8ee8448`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8ee844866029989716e60c4f03fd6938998584b1))

- Update docs
  ([`cbb0dd9`](http://gitea.alexlebens.dev/alexlebens/docs/commit/cbb0dd90d91a8a0946ba0b41bd81df6bcdf5ee0a))

- Update prot
  ([`bdf048a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/bdf048afd990c3261f0d16dc66b84a968904bdc7))

- Update resources
  ([`8331924`](http://gitea.alexlebens.dev/alexlebens/docs/commit/83319247b3082c111f33e54115732c64615e7a7e))

- Update workflows
  ([`ba712b8`](http://gitea.alexlebens.dev/alexlebens/docs/commit/ba712b820365e3c5ffce13767c0b71ca3ec50314))


## v1.70.0 (2026-11-11)

### Chores

- **deps**: Lock file maintenance
  ([`ec14989`](http://gitea.alexlebens.dev/alexlebens/docs/commit/ec14989a28e4c4d93d79dee8f55eac956c3a686c))

- **deps**: Update dependency croniter to v7
  ([`be238e7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/be238e776dd7b5a9580c69ee365df09c7e50627c))

### Continuous Integration

- Workflow dispath
  ([`129a454`](http://gitea.alexlebens.dev/alexlebens/docs/commit/129a454a6e367647c93ad0b62950fbd2657e2e3d))

### Documentation

- Auto-sync documentation infrastructure
  ([`b88a788`](http://gitea.alexlebens.dev/alexlebens/docs/commit/b88a78808c8127eed08acebb605f43c86f373d16))

- Auto-sync documentation infrastructure
  ([`beca93e`](http://gitea.alexlebens.dev/alexlebens/docs/commit/beca93ee37b3cc75f06e32ae56ed079236c1c54f))

- Auto-sync documentation infrastructure
  ([`e0f2beb`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e0f2beb832b11938f72d0949761e1278f0c12730))

### Features

- Add ai assistant plugin
  ([`da45149`](http://gitea.alexlebens.dev/alexlebens/docs/commit/da451490b51b48b8c6f1330903e7b351d1300651))

- Add cron to prune images
  ([`15429f5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/15429f53015d857062cd757a6f81637034870a6c))

- Add harbor tofu
  ([`6180be3`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6180be35a17d424cf856f93c819e4fc928124430))

- Add pocket tts
  ([`a32de28`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a32de284939bbf1cfe36b870a523e440f5838a91))

- Adjustment to noise filtering
  ([`2202e26`](http://gitea.alexlebens.dev/alexlebens/docs/commit/2202e268b1eca329eb54f6da61e034aa450d4f24))

- Change pd05wd settings
  ([`94aa81a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/94aa81a5ae3983c53d1dc12ea2eaab0af342bb60))

- Run prettier with mise
  ([`c274540`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c27454090d210e112330d38c230c88e4be7fe75b))

- Update docs
  ([`3fb97bd`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3fb97bd44de34fe32e0e97127777db22dcb4f077))

- Update docs
  ([`2e2cefc`](http://gitea.alexlebens.dev/alexlebens/docs/commit/2e2cefc3b0fd4b461000afcd9ba31a81fccb9721))

- Update docs
  ([`22fbe83`](http://gitea.alexlebens.dev/alexlebens/docs/commit/22fbe83a54173e6ed0805fc699ef1bcd3b1383e3))

- Update harobr tofu
  ([`af6022f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/af6022fa485684049d03f66a38208ed3b6c4f370))

- Update helm chart docs
  ([`02385ff`](http://gitea.alexlebens.dev/alexlebens/docs/commit/02385fffddcb0a3db281a266e93424021538da3e))

- Update monitoring on pd05wd
  ([`aa9d0d9`](http://gitea.alexlebens.dev/alexlebens/docs/commit/aa9d0d99ff477fec28fe5bb08bd51e8619aed951))

- Update pd05wd docs
  ([`4610bfb`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4610bfb10bccad5a4e6391e0d51d97714abb3b9a))

- Update pocket-tts
  ([`69c9a58`](http://gitea.alexlebens.dev/alexlebens/docs/commit/69c9a58b5f2f3c1c9768c70067c8e8c73d89f93c))

- Update workflows
  ([`f062f03`](http://gitea.alexlebens.dev/alexlebens/docs/commit/f062f03f8d38e6f45a8aced071880dd2f03d4e3f))


## v1.69.0 (2026-11-09)

### Bug Fixes

- Tailing whitespace
  ([`c97b5a4`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c97b5a46cc8a0f6a0bfeebd8caf897293c931cd4))

### Chores

- **deps**: Lock file maintenance
  ([`0200f15`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0200f150618e3c03d11dca3a25756e53a0990449))

- **deps**: Pin dependencies
  ([`55b11ed`](http://gitea.alexlebens.dev/alexlebens/docs/commit/55b11ed9b0356dfa0e9cf95674bac0c235c520e6))

- **deps**: Pin python to ==3.15.2
  ([`0908bee`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0908bee911f2dfb3eb8a7271b6bcd32ef72c0003))

- **deps**: Update dependency gitpython to <3.2.2
  ([`3507bf8`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3507bf8bb7bc732230c0f94fdf30d9e0cf630fe8))

- **deps**: Update dependency gitpython to v3.1.62
  ([`d02b7ff`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d02b7ff263aff0d6237ffa822edcf21b78d1bbb3))

- **deps**: Update dependency gitpython to v3.2.1
  ([`1cc236c`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1cc236ceac4a5f46d3a7e363e43af1d334965ef9))

- **deps**: Update dependency prettier to v3.9.10
  ([`681660c`](http://gitea.alexlebens.dev/alexlebens/docs/commit/681660cb162e22468af5a57123924cebdb1262b1))

### Continuous Integration

- Add test mise workflow
  ([`6c15358`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6c153582c02df1cfb2fdd07742648170ffc537dc))

- Execute directly with mise
  ([`37de7cc`](http://gitea.alexlebens.dev/alexlebens/docs/commit/37de7cc6ffdbd16b424426327d3f9f356777217e))

- Explicit pin to version
  ([`433c79f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/433c79fd0c8935b9b15f7fb3c50e930ab5929d01))

- Ignore certain mise files
  ([`ea345b7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/ea345b7f4bad356c747ba5781166a9b903425879))

- Ignore certain shellcheck errors
  ([`317ecdd`](http://gitea.alexlebens.dev/alexlebens/docs/commit/317ecddf24530ccfaf39c8463fc73151fa1e356f))

- Manage versions with pyproject, mise, and uv
  ([`8947d28`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8947d282b59b193d1ad6ec80158ee558ff20da84))

- Minor tweaks to formatting
  ([`eb04645`](http://gitea.alexlebens.dev/alexlebens/docs/commit/eb04645b87c96ec195a3134e40c8ea4e470ed48c))

- Run with mise tasks
  ([`93d935c`](http://gitea.alexlebens.dev/alexlebens/docs/commit/93d935c687f0e4b1749af8686a21887b5e733541))

- Run with uv and mise tasks
  ([`8acad2f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8acad2f9114cfa9d63b5c5c30eef7850070d081e))

- Update precommit
  ([`e14e125`](http://gitea.alexlebens.dev/alexlebens/docs/commit/e14e125b17ab99e328e2dd666cc3e895bd23210b))

- Update to test mise scripts
  ([`3ea0a6f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3ea0a6fcb619bee90939924ab84c91d68a9d09a3))

- Use uv to run semantic release
  ([`1a71982`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1a7198261c8c767809cbcc40cf22fa206d9bbca8))

### Documentation

- Auto-sync documentation infrastructure
  ([`b57576b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/b57576b07317eb32a8e9633743c4b862703ec48a))

- Auto-sync documentation infrastructure
  ([`25de711`](http://gitea.alexlebens.dev/alexlebens/docs/commit/25de711b4c62435d4ebac3d482c29fef8cfeb79a))

### Features

- Add mise files
  ([`a57ace4`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a57ace4332d39c06a94c895a0a2c725190f7d470))

- Add pyright paths to mise
  ([`0d96e90`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0d96e9047eace6c11277dbf9de108a3df385a79e))

- Move scripts to mise tasks
  ([`3f6bbef`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3f6bbefa4ecf68582fc0ea351340020225d322df))

- Reduce for token efficency
  ([`adbf16d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/adbf16da8dc98b68e3391c4bdf8277c47ef1abbe))

- Remove workspace file from tracking
  ([`14a9839`](http://gitea.alexlebens.dev/alexlebens/docs/commit/14a9839963c9e7c9a68b3b310c2af0047402a075))

- Run using mise tasks
  ([`cc2bbca`](http://gitea.alexlebens.dev/alexlebens/docs/commit/cc2bbcaa3281cbd541dc1114420b353112bfd1b2))

- Separte rules and skills for doc authoring
  ([`4f6e114`](http://gitea.alexlebens.dev/alexlebens/docs/commit/4f6e114ed80c34b4ab560928461d6708e9010700))

- Sync docs
  ([`d186317`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d186317108372f24cf871724af18101209c9fecb))

- Track prettier and mise
  ([`42d7d6c`](http://gitea.alexlebens.dev/alexlebens/docs/commit/42d7d6c9d48ff3e805297e294608f9cf662797a4))

- Update AGENTS
  ([`99573e2`](http://gitea.alexlebens.dev/alexlebens/docs/commit/99573e2462baf3bd478b6ba8cfcbca21940f1603))

- Update docs
  ([`cb767d1`](http://gitea.alexlebens.dev/alexlebens/docs/commit/cb767d1508990ab084be411497047690ca0292fa))

- Update lock
  ([`b5594de`](http://gitea.alexlebens.dev/alexlebens/docs/commit/b5594de835cbe01f0f7d96acf87083c4128ac26b))

- Update README
  ([`3b600af`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3b600afb29c0636e84417250b03eb71fdab86f28))


## v1.68.0 (2026-11-08)

### Chores

- **deps**: Update dependency zensical to >=0.1.0
  ([`c987bf8`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c987bf820449591ce06bd358a76420ec06d97b5f))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.1.0
  ([`81aa6e4`](http://gitea.alexlebens.dev/alexlebens/docs/commit/81aa6e4a618f44638f6f3b44863c1ee74bfe156a))

- **deps**: Update docker/login-action action to v4.8.0
  ([`5fb25d4`](http://gitea.alexlebens.dev/alexlebens/docs/commit/5fb25d4ccb4ebd72928fffa57b00e81cfb585385))

### Documentation

- Auto-sync documentation infrastructure
  ([`8c3ed25`](http://gitea.alexlebens.dev/alexlebens/docs/commit/8c3ed252aae743e0046f26426cc541a9362cc3c1))

- Auto-sync documentation infrastructure
  ([`ced4d14`](http://gitea.alexlebens.dev/alexlebens/docs/commit/ced4d141fcf1b4f04f0fe9007de7815d569e56d0))

### Features

- Update api versions docs
  ([`963c47b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/963c47b1ef7deef429e3983c7a4933f497c7eae0))

- Update docs
  ([`a201b34`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a201b34e1d63d24c60d1a10913898c27382f19ff))

- Update docs
  ([`928941f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/928941fb675426844869b6888d5e38629133ff18))

- Update docs
  ([`12e9c17`](http://gitea.alexlebens.dev/alexlebens/docs/commit/12e9c17608daba813ec410a38a22bfaa2387c80c))

- Update docs
  ([`bc4b719`](http://gitea.alexlebens.dev/alexlebens/docs/commit/bc4b719cf313c8ca6b547045832bb7ccfccf08eb))

- Update extract resources to include CRDs
  ([`203bb83`](http://gitea.alexlebens.dev/alexlebens/docs/commit/203bb83188b336351d979add47196417895d2a1e))

- Update subwave
  ([`49eb3cd`](http://gitea.alexlebens.dev/alexlebens/docs/commit/49eb3cd3c20f85072d3ef725c4dfb843ad6a19e6))

- Update tailscale
  ([`2c0fe93`](http://gitea.alexlebens.dev/alexlebens/docs/commit/2c0fe93fb851740873bcdff745e2764e0ed3c66f))

- Update version
  ([`7c03a8b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/7c03a8b1a10d7596600fb4ceefa58e253052a444))


## v1.67.0 (2026-11-06)

### Bug Fixes

- Bug in script causing race condition on adding links to guides
  ([`36eeb40`](http://gitea.alexlebens.dev/alexlebens/docs/commit/36eeb4038c0fad951d3b06ee97df7a621bcb7bbf))

### Chores

- **deps**: Update actions/cache digest to 55cc834
  ([`6dc66c5`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6dc66c509e81a968dd2ec7be70c4387c1a08d451))

### Continuous Integration

- Use builtin command
  ([`94844c7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/94844c76bb8f47a1feb702e7faff7ffb9c464ffd))

- Use slim image
  ([`6de17dd`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6de17ddc1713d47fee33ee1b7a3906c27e3a5e48))

### Documentation

- Auto-sync documentation infrastructure
  ([`0ca945f`](http://gitea.alexlebens.dev/alexlebens/docs/commit/0ca945fa6a6ff57e451fdadc7eaf404cb5ad04e2))

- Auto-sync documentation infrastructure
  ([`9a4a826`](http://gitea.alexlebens.dev/alexlebens/docs/commit/9a4a82658a0fbde11c0c6eee512fa7dcd256075d))

- Auto-sync documentation infrastructure
  ([`9cb56be`](http://gitea.alexlebens.dev/alexlebens/docs/commit/9cb56beca2bbcb1d5dc4e408dcef814e7963c52f))

### Features

- Add AGENTS.md
  ([`455c143`](http://gitea.alexlebens.dev/alexlebens/docs/commit/455c14369c229f64cdd57555b49c5d9d40230077))

- Add build limits
  ([`7d2c716`](http://gitea.alexlebens.dev/alexlebens/docs/commit/7d2c71679b85077792115284175e3ad290cea06a))

- Add location info
  ([`c3d9c7d`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c3d9c7dfdfa9e984362868a822110807211dff6f))

- Update docs
  ([`09bc049`](http://gitea.alexlebens.dev/alexlebens/docs/commit/09bc049df326002a471a0267fb40ca2c386fdd2b))

- Update docs
  ([`7713fdc`](http://gitea.alexlebens.dev/alexlebens/docs/commit/7713fdc51a49c42a0fbf2f188c4b2ab2a9d00445))

- Update docs
  ([`2232498`](http://gitea.alexlebens.dev/alexlebens/docs/commit/223249857454749381e50a07335dd31dd3990d7a))

- Update docs
  ([`425c2c6`](http://gitea.alexlebens.dev/alexlebens/docs/commit/425c2c66063a27914817ca3d8e3d6e00f5efcd6f))

- Update postfix
  ([`b0bb118`](http://gitea.alexlebens.dev/alexlebens/docs/commit/b0bb1186830958622cfbb9b12981ad6c6336faa3))


## v1.66.0 (2026-11-04)

### Chores

- **deps**: Lock file maintenance
  ([`9198c03`](http://gitea.alexlebens.dev/alexlebens/docs/commit/9198c03041df5dcfccc62aa35568768a3890b683))

- **deps**: Update azure/k8s-set-context digest to 8698eba
  ([`da7152b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/da7152b0c32bc84ecb59e6d11064d0f849dac56b))

### Continuous Integration

- Replace guarddog with trivy
  ([`3441392`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3441392d6ef5b704e8b723b50b2de7ae3efa8561))

- Use config for actionlint
  ([`1d856d0`](http://gitea.alexlebens.dev/alexlebens/docs/commit/1d856d018973eb048cce7af71f8c0929d9a9a801))

- Use insecure
  ([`a4486d4`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a4486d480f2371a68d00371f01c3911701850b5d))

- Use ubuntu-runner and built in tools
  ([`c713709`](http://gitea.alexlebens.dev/alexlebens/docs/commit/c713709a5bd1623771c3afcc72704a0353c213e5))

### Documentation

- Auto-sync documentation infrastructure
  ([`5b06e34`](http://gitea.alexlebens.dev/alexlebens/docs/commit/5b06e34cc5deb5ff76aaecc19ee68691e88327e7))

- Auto-sync documentation infrastructure
  ([`d12d059`](http://gitea.alexlebens.dev/alexlebens/docs/commit/d12d059037dff287ed5ead0e830765687f9e8775))

- Auto-sync documentation infrastructure
  ([`05d4e8a`](http://gitea.alexlebens.dev/alexlebens/docs/commit/05d4e8afb634220296a6b4a73504d8abd5c5c740))

### Features

- Add agents for rules
  ([`aef8437`](http://gitea.alexlebens.dev/alexlebens/docs/commit/aef8437ee1de2d9a91823810c5fdb89d50da338f))

- Include appUrl
  ([`36e39a7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/36e39a7bad78bd249f99e5872987b76e76940fba))

- Standardize naming
  ([`2c4beaa`](http://gitea.alexlebens.dev/alexlebens/docs/commit/2c4beaa3b94c1577660281aef569dba2e6736848))

- Update docs
  ([`a577d59`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a577d5912d3d598be635c5c6b19429a32195708a))

- Update docs
  ([`88623be`](http://gitea.alexlebens.dev/alexlebens/docs/commit/88623be713deead8c668087db493001c79a971ca))

- Update gitignore
  ([`175ef2c`](http://gitea.alexlebens.dev/alexlebens/docs/commit/175ef2c165c32e164ff5622d785ba6963cacc764))

- Update lock
  ([`a51d628`](http://gitea.alexlebens.dev/alexlebens/docs/commit/a51d6281a08ce69d62c4e57ec83df383b2ead140))

- Update plex
  ([`3f5cc49`](http://gitea.alexlebens.dev/alexlebens/docs/commit/3f5cc49ada9c35ebe7ff9d814b5858bf871793b4))

- Update postfix
  ([`6dd3654`](http://gitea.alexlebens.dev/alexlebens/docs/commit/6dd3654f362b8263e8bac6c62508d560029de018))

- Update postfix
  ([`45c3c97`](http://gitea.alexlebens.dev/alexlebens/docs/commit/45c3c97a3d1a6cb5eb3139a56072bbc421808706))

- Update postiz
  ([`61329bd`](http://gitea.alexlebens.dev/alexlebens/docs/commit/61329bd52e3f5146e2dcc0ec5b543677d1dce10c))

- Update prowlarr
  ([`5ceeef7`](http://gitea.alexlebens.dev/alexlebens/docs/commit/5ceeef77ee94a6eacbe6180eade18e52513c0e92))

- Update psmdb
  ([`5223c0b`](http://gitea.alexlebens.dev/alexlebens/docs/commit/5223c0bd2326991a5c9a836ea0cb94ca0f2a65ea))


## v1.65.1 (2026-11-01)

### Chores

- **deps**: Update dependency zensical to >=0.0.74
  ([`c174489`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c174489a12a875cdabbc1302594c554e23c2f5c6))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.74
  ([`5d0135d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5d0135d6ee3ca23b48e5caff3e22db96017291bc))

### Documentation

- Auto-sync documentation infrastructure
  ([`9cf9d1d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9cf9d1d02e4821c47572770a9e5f3035cf2e24e6))


## v1.65.0 (2026-11-01)

### Chores

- **deps**: Update astral-sh/setup-uv action to v10.3.3
  ([`3756ae8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3756ae898a77a81cc9ba1d74ca59d925fb98fd42))

### Documentation

- Auto-sync documentation infrastructure
  ([`2d5ba2e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2d5ba2e85c4e45cb535ae50bc5612dcabbb1ec63))

- Auto-sync documentation infrastructure
  ([`ac170fa`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ac170fabce40d4cbe2774324debf376a4a8115de))

- Auto-sync documentation infrastructure
  ([`dfb4bcb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/dfb4bcb469ab0baaa50007e339b12eaf130b8006))

- Auto-sync documentation infrastructure
  ([`982f95b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/982f95b524f57f78a5859c0b2aee8af867160af2))

### Features

- Add pipedash
  ([`3eb9ac6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3eb9ac684d0faf1e8ef48af308be15261135f15f))

- Add prom rules for disk issues on external nodes
  ([`04a8bd3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/04a8bd3b75b25e6b12da3c71d0568ac94bc15de3))

- Incrase limits
  ([`494b74a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/494b74ae60c50e50a810d07588375a55bf788604))

- No kill on docker compose
  ([`2089dd9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2089dd90c73a53ec7edd61a5aef68733efc0e9e1))

- Split keys for desktop models
  ([`7a0105d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7a0105d78e7c14045dea477b296e54d32f2da21a))

- Update docs
  ([`d7197c8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d7197c850162e32695a7235952bf4a687b0accb8))

- Update docs
  ([`c1d7930`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c1d7930d76cfa29055126ef3e3faabd31b2eec83))

- Update docs
  ([`d375fdc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d375fdc0a3e6ed7d9b45f070ebf546c1f1c4492e))

- Update docs for komodo periphery deployment
  ([`992f8df`](https://gitea.alexlebens.dev/alexlebens/docs/commit/992f8df77c0096f4265c6ad392c981d6248211e1))

- Update llama docs
  ([`2344441`](https://gitea.alexlebens.dev/alexlebens/docs/commit/23444412f4d7319303ba6cbd1156a3da46ba7294))

- Update llamam docs
  ([`6713959`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6713959ce29809a6570372fb9b56ed939b5ceb1f))

- Update lock
  ([`9e8b347`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9e8b3474fdc9ec1b13f8f24647da470f8238b7a3))

- Update omnitools
  ([`1a82923`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1a829239b358d63d01847103f674b9c6bdee80b0))

- Update open-archiver
  ([`5832a5a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5832a5a54b7a03612ef0fa484f79ba32afd34983))

- Update outline
  ([`d5b8846`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d5b88466e0ede709bb4ab3e0895bc8261ef0c304))

- Update qbitorrent
  ([`dcb73b2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/dcb73b2cb5db1a44224614a60835a20359a3c03f))

- Update to latest standard
  ([`d174699`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d17469971811d6b8a3c7c1bdbeec8ee40f2fbb5f))


## v1.64.0 (2026-10-28)

### Chores

- **deps**: Lock file maintenance
  ([`9b8318d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9b8318dacf2926c0b6db3eb136f317dba1020e1e))

- **deps**: Lock file maintenance
  ([`4afd884`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4afd884b4de53899d30f543b714a627bf3319b92))

- **deps**: Update dependency zensical to >=0.0.73
  ([`0322fbe`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0322fbeee5f9cf5d8b4b4e7fc7c7fe789743bc6e))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.73
  ([`fc1152e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/fc1152e2c63fa8dfb4e200c7657e39ba8e9db02f))

- **deps**: Update python to >=3.15.2
  ([`4845591`](https://gitea.alexlebens.dev/alexlebens/docs/commit/48455910a0f8489ac2e58625d4e6fb85404321da))

### Continuous Integration

- Update python version
  ([`9c896bd`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9c896bd66c25525287ddc4da1a97d64691f18b13))

### Documentation

- Auto-sync documentation infrastructure
  ([`013c3ea`](https://gitea.alexlebens.dev/alexlebens/docs/commit/013c3ea33cb9d267ad233c11512fab6adef9705c))

- Auto-sync documentation infrastructure
  ([`b90a31c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b90a31c518480decfacb702fa2030a8d5c7bf5be))

### Features

- Change port
  ([`ecf33ec`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ecf33ec42c6082b754726a47a6338e307f790873))

- Sync docs
  ([`866a70b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/866a70bbcdd91187b3d8397b184dc5700d5856c5))

- Update docs
  ([`70481ac`](https://gitea.alexlebens.dev/alexlebens/docs/commit/70481ac47daeeee321d0647af6e6cceec7c62648))

- Update eraser
  ([`882f304`](https://gitea.alexlebens.dev/alexlebens/docs/commit/882f304984a350fbad8f5e1b52aaf9aee176fda7))

- Update lock
  ([`7f953c3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7f953c3789e9d63362c201a48917908ffed54be8))

- Update schedules
  ([`d9daadf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d9daadf261efeb462dc0ae437d2d69dbaceea699))

- Update standards for trek
  ([`faa40bd`](https://gitea.alexlebens.dev/alexlebens/docs/commit/faa40bd33877df3313057a3df5d3341dcb30a4fc))

- Update tubearchivist
  ([`eab3d12`](https://gitea.alexlebens.dev/alexlebens/docs/commit/eab3d129d4265581714ee501cd7459d52d5ed8b4))


## v1.63.0 (2026-10-26)

### Documentation

- Auto-sync documentation infrastructure
  ([`f82fdd8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f82fdd84cde67649e81451e32c0388b762588be5))

### Features

- Add key for llama
  ([`3c32fe6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3c32fe6d7c6315512786f764a6942e475ab16862))

- Update arguments for llama
  ([`0e67607`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0e676079c619e149f8e30857930d0b70ca7c98ac))

- Update for removal of ollama and replacement by ai gateway and llama
  ([`31cea06`](https://gitea.alexlebens.dev/alexlebens/docs/commit/31cea062fe16992608bc1033f82c1067925b8d25))

- Update llamam docs
  ([`1f9beae`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1f9beaee5fd3f815a6523c5e3e2ee799129d00cb))

- Update script to use public repo
  ([`0a11cd8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0a11cd86396b13ddbd584e6a270ac7676ade751f))


## v1.62.0 (2026-10-25)

### Documentation

- Auto-sync documentation infrastructure
  ([`9556b3d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9556b3d41513091ff12309fc7bfed6287ad5d5a2))

- Auto-sync documentation infrastructure
  ([`b958163`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b958163b48cc0b62754af0f160a39f0b1e5adc8d))

- Auto-sync documentation infrastructure
  ([`ac7c276`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ac7c276b508d0f13fcf7bde243191e6ab65f4aab))

### Features

- Add doc on desktop monitoring
  ([`b792dee`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b792dee54b2fee7002115a1f513f5387888b87ec))

- Remove litellm from librechat and rely entirely on ai-gateway
  ([`c3a21de`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c3a21dee89dd3483aaed3d0400bd5e57d7224ee6))

- Set mtu size in config
  ([`df3b8c1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/df3b8c1cb4218cb79fb1cee6274497cfa0104a3c))

- Update details
  ([`f95a216`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f95a216bcdfd688904ce0d179edfd94fb766e86d))

- Update docs
  ([`4d4ddc0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4d4ddc0379c7783bcd6a7c7224d3a30b5c38556c))

- Update docs
  ([`ea18e0c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ea18e0cff90646b66ceda03e6390ce725034044d))

- Update docs for komodo periphery changes for synology
  ([`7c9b4c3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7c9b4c3a888d51b5486503f507650499f0ff2abe))

- Update images
  ([`ae54f1f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ae54f1fb749c7ba18c2bf95147c915625bed1bba))

- Update lock
  ([`d192306`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d192306dcea2f4ad07e5e0ad2943a3a59a3216c5))

- Update processing notes
  ([`446f966`](https://gitea.alexlebens.dev/alexlebens/docs/commit/446f966d4d80d141b3263dffcc2ce78262e57e18))

- Update way to update hosts
  ([`f5d384a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f5d384a572956c56efb900cd1905f96ab48961f2))

- Update way to update hosts
  ([`1b074f5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1b074f57aa615c846609a1e4847171b660b1f36f))

- Use deployment and shared filesystem
  ([`4e07be9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4e07be9677d62ddeb99554f8674b9f9ccab5fcc4))


## v1.61.0 (2026-10-24)

### Documentation

- Auto-sync documentation infrastructure
  ([`dcbc650`](https://gitea.alexlebens.dev/alexlebens/docs/commit/dcbc65018dd87190e615e6bc40a79e96074c98bf))

- Auto-sync documentation infrastructure
  ([`c21baa8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c21baa80e7a6e089b8bbf35e894321767d04a74c))

### Features

- Add ai-gateway
  ([`272eb2f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/272eb2f1597965d9425c7f7e3808383a31a48886))

- Add doc on configurating pd05wd for komodo
  ([`6be8e74`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6be8e742857a2f63778b53d6496a878343231a65))

- Add komodo for pd05wd
  ([`1215ff6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1215ff63a95216d454e9b6dd79fcbb18171402de))

- Add llama-server
  ([`f8214d2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f8214d2bf82f0cb14e803f4f4fd2d383a71e2365))

- Update docs
  ([`96e0b27`](https://gitea.alexlebens.dev/alexlebens/docs/commit/96e0b27f0d173b3a78e3fa7438f640b146932d95))

- Update lock
  ([`3a34a94`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3a34a94e4d4c267264a06b62ac24d0cd2bdae308))

- Update pd05wd docs
  ([`26904cf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/26904cfc5e51fdb0de71ab6111c929702d029251))


## v1.60.0 (2026-10-23)

### Chores

- **deps**: Update actions/setup-python digest to 6d4fd22
  ([`bb9915b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/bb9915bf2fd4b88204bf311e17526c65c78f0abb))

- **deps**: Update astral-sh/setup-uv action to v10.3.2
  ([`dfbc8c1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/dfbc8c191ca5ec13c451a9333087999da526d258))

- **deps**: Update dependency zensical to >=0.0.72
  ([`3767580`](https://gitea.alexlebens.dev/alexlebens/docs/commit/37675803fdb182bac536c974347c8a46c81dc215))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.72
  ([`30d1032`](https://gitea.alexlebens.dev/alexlebens/docs/commit/30d10325354298d83a14380f171c8b151af63852))

- **deps**: Update docker/login-action action to v4.7.0
  ([`c7c4900`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c7c4900181b1d4af122bdfa65c401a74e1d9502f))

- **deps**: Update python to >=3.15.1
  ([`5428bd3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5428bd38cf4c8f983d5c7cea4353ca247b8b9eba))

### Continuous Integration

- Change pin
  ([`17f68c5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/17f68c5f76e89ebf03aa6b088770fd12fe7052a0))

- Lint workflow
  ([`2cbcc32`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2cbcc32a21ad60e395c0a5892260c46a480af29a))

- Ruff script
  ([`b651f06`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b651f06038937e835ba3929196dc2223f6361176))

- Update script
  ([`abc03d8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/abc03d8d4dbe7372048855976eeb2e3aaf496910))

### Documentation

- Auto-sync documentation infrastructure
  ([`46a927a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/46a927a7c28bddf473afaab948494444ded83677))

- Auto-sync documentation infrastructure
  ([`9700d72`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9700d72e416aeb12686b1a7e491d838a0536363e))

- Auto-sync documentation infrastructure
  ([`44f756b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/44f756bd2110e13bac1d839c349906efe3546275))

- Auto-sync documentation infrastructure
  ([`3ed7c21`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3ed7c21ade34b4bf2367ebf12a707099bb5223d5))

- Auto-sync documentation infrastructure
  ([`3f5482d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3f5482d4369643c85f7be08ee962a7584929ddf6))

- Auto-sync documentation infrastructure
  ([`becede7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/becede7b7d220532555ac0270eb2791b60db504a))

- Auto-sync documentation infrastructure
  ([`fbd15da`](https://gitea.alexlebens.dev/alexlebens/docs/commit/fbd15dadd9d170cd5cabcc13934e8ac8c42bd7e7))

- Auto-sync documentation infrastructure
  ([`595b6ca`](https://gitea.alexlebens.dev/alexlebens/docs/commit/595b6ca04b710b73ae2f579c2915b9445be5181a))

### Features

- Ignore token for push
  ([`b8dfea6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b8dfea68c7b79fc3fb0af65c47232a1d99f27f0b))

- Remove demo csi for synology
  ([`74326ca`](https://gitea.alexlebens.dev/alexlebens/docs/commit/74326cade4f6f5403d919f01e2319f1ce6103ff7))

- Remove link
  ([`a0a23a7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a0a23a75fb044461a39147a696850bb0a933da6a))

- Update docs
  ([`7656269`](https://gitea.alexlebens.dev/alexlebens/docs/commit/76562696bcaf4c5d5389b4975807313b07fe1ca8))

- Update docs
  ([`c437eaa`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c437eaa5f6342e58ab1bd92663cb48c2901e8cbe))

- Update docs
  ([`b614081`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b6140810f11a887d936050fab43225ce95dc5922))

- Update docs
  ([`d7cf442`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d7cf442c880f5aef1aa569fe1deb869cd0ef6e82))

- Update docs
  ([`3d45104`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3d45104c5dc0702be278b8de408743287b336b55))

- Update docs
  ([`0dd229a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0dd229a11058917ed7748611977ec67f7855573a))

- Update navidrome
  ([`387a59b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/387a59bbb21007a9bfad99a57b7932c6a823f3ba))

- Update notes
  ([`ed98173`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ed98173845aa31bb13dbf6f3900bbf9df0ba109c))

- Update notes
  ([`e050b41`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e050b41c9024273b59fe3561fcbe6ff64d1e611d))

- Update ntfy
  ([`2c140ee`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2c140eed8420c0f9b6c52a333353df6a7bb23c0c))

- Update openbao
  ([`5bdaeda`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5bdaedae68bbde0404310f553482208cdfef2b12))

- Update openbao
  ([`0368d94`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0368d94f7ef594e9bb41ea87bf4964fa7773dce6))

- Update schedules
  ([`20a5c9d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/20a5c9da52d3639f264332ef6222c68c83f2847e))

- Update schedules
  ([`b727a39`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b727a39714e9b4ffd19dd25a6839f897fb74bd6b))


## v1.59.1 (2026-10-18)

### Chores

- **deps**: Lock file maintenance
  ([`6580f24`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6580f2433408af4db38d284994d182cd7fe76809))

### Documentation

- Auto-sync documentation infrastructure
  ([`8686b2d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8686b2d564aad032c424a35ea80b2a89a230d26a))

- Auto-sync documentation infrastructure
  ([`74083b9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/74083b9d8bcc14d4f14cf4c511291730d0e8269e))


## v1.59.0 (2026-10-18)

### Bug Fixes

- Wrong link
  ([`5bbab1c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5bbab1cc840a718e4277797f90861b3464fa3b7e))

### Chores

- **deps**: Update python
  ([`bc5ef90`](https://gitea.alexlebens.dev/alexlebens/docs/commit/bc5ef90a053fc5c47946bf9f60c7f6af73ce1f44))

### Continuous Integration

- Group all python upgrades together
  ([`2ddce4e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2ddce4e1bd199d453dafaf3961a5adff5761efc9))

### Documentation

- Auto-sync documentation infrastructure
  ([`f356e5f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f356e5f62474956a1f1f5c7da1f503291123b42c))

- Auto-sync documentation infrastructure
  ([`8f9c1e5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8f9c1e519833c02a41b983384086f9d79e47a305))

- Auto-sync documentation infrastructure
  ([`db38f6e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/db38f6e5a1c6f21bc1427f1a837b22aa21c1b0c4))

- Auto-sync documentation infrastructure
  ([`27bc352`](https://gitea.alexlebens.dev/alexlebens/docs/commit/27bc35230c9ecaf4b1bbe0bf0c3f35bcf0ee3d94))

### Features

- Add reloader
  ([`f04d1ac`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f04d1ac57b7ac7ad3323276f67f47adc24e0e95c))

- Add thingport
  ([`a141b32`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a141b32732e885fb3667783e7da9e09800eeb54b))

- Rebalance backups schedules
  ([`8ad1a70`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8ad1a70369a2db3f96e54d36254dbbc01710c74d))

- Rescedule
  ([`74165e7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/74165e7579e7aacb81e1a75ec701c11f6eba558d))

- Update docs
  ([`330d7b4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/330d7b4cf9f10ec3c941ac84b9a1f2996e7ad1a9))

- Update kublet approver
  ([`d3a7e40`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d3a7e40094751a01e43b13a3d34ed9163ba057ea))

- Update lanuage tool
  ([`b3df9fa`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b3df9fa72c5ffbe9c2bcb6b001c8f5fe56b2960c))

- Update librechat docs
  ([`a0b2adb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a0b2adbfd524101dc88f7f54970217eb19b28216))

- Update lidarr
  ([`aa1afed`](https://gitea.alexlebens.dev/alexlebens/docs/commit/aa1afed90073e669c5aea1cd9a4c53ab3a13fe4c))

- Update loki
  ([`356c62b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/356c62bebe7e6096d1f1496bdc1f45b7f541a7d6))

- Update mariadb docs
  ([`671cf81`](https://gitea.alexlebens.dev/alexlebens/docs/commit/671cf813afd486223f7014afde24d16a29482123))

- Update matris docs
  ([`00ad4f4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/00ad4f42b3698af50d382e8ee733b4f9c920bcef))

- Update reloader
  ([`60410fc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/60410fce91c44918e276265d783724e3f84cd23d))


## v1.58.0 (2026-10-16)

### Chores

- **deps**: Update dependency zensical to >=0.0.71
  ([`a070a3f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a070a3f8e65455f4bd8a007bdf8f70ddf42fd6e7))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.71
  ([`22459b7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/22459b7b12e60f701971ce9edf30ebde3d5c8217))

- **deps**: Update python to >=3.15.0
  ([`bbaa245`](https://gitea.alexlebens.dev/alexlebens/docs/commit/bbaa24514af14e633df3d0b4203c962d4fd6a0a1))

- **deps**: Update python to >=3.15.0
  ([`4907a2c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4907a2c4ac931cf2853e33e3bab91d42ba9ea370))

### Continuous Integration

- Downgrade python
  ([`4154e2f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4154e2f853b505b2f538a1a526bc01e519b22e12))

### Documentation

- Auto-sync documentation infrastructure
  ([`7fe97ff`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7fe97ff43139ce43f731a6d548a53113238f0cd2))

- Auto-sync documentation infrastructure
  ([`40726a4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/40726a47546404146ddef715c863056f15e422cc))

### Features

- Add komodo mcp server
  ([`6effe7a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6effe7ab2c923eeb8fdcfda80e5c194e28ac71bb))

- Downgrade python to 3.14, prevent minor automerge
  ([`43227f4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/43227f4e35f5e358e304c0c12ea26f9396860f47))

- Update docs
  ([`14db784`](https://gitea.alexlebens.dev/alexlebens/docs/commit/14db7847c1da791d67b08041f129c584612229e3))


## v1.57.0 (2026-10-16)

### Documentation

- Auto-sync documentation infrastructure
  ([`9021d77`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9021d774254740264b07d7db2f3a1c942c7ed744))

- Auto-sync documentation infrastructure
  ([`ba904b2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ba904b23a991827779f96cc6d3ecc780fa3574e9))

### Features

- Update docs
  ([`6be0c48`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6be0c4885d8403c01386c97c8796c1b32c26784a))

- Update docs
  ([`3648388`](https://gitea.alexlebens.dev/alexlebens/docs/commit/36483883aa187c4701953426103c56148f3e32a8))

- Update docs
  ([`d9fdbb0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d9fdbb015aca156a938f6dfdf1b7d66bef0fa34d))

- Update docs
  ([`0e5e7d5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0e5e7d5a32f7ec4a2c9a3feaf2bf0a48701fb58e))

- Update docs
  ([`b6345b5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b6345b59a2a23572e89ef8af9374a4a3420aef81))

- Update docs
  ([`613fa09`](https://gitea.alexlebens.dev/alexlebens/docs/commit/613fa09e9e0c329dc74691d3fd0bf3ce4e1faf71))

- Update docs
  ([`5d24949`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5d2494924ea4c03b3416b895bbcd85a1dc7650aa))

- Update hompage docs
  ([`7c79984`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7c79984a02a1fb7c40fe647d6f7d806a2a9b12ad))

- Update houndarr
  ([`6dc39ea`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6dc39ea1ed72b83a4450dbfb3b05a28c699de5a9))

- Update jellyfin
  ([`848d42d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/848d42dd5e8fcbe74f12273474fb17d3a2f43b17))

- Update karakeep
  ([`7825b59`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7825b5965f538486d52feabb14a162c6e789e1b3))

- Update librechat docs
  ([`48254b0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/48254b0addd5dc3406402709fb2524c5b5bf409a))

- Update librechat docs
  ([`714a823`](https://gitea.alexlebens.dev/alexlebens/docs/commit/714a8233a9885c506c3b20550c576bce498e38e1))

- Update lock
  ([`41b3e19`](https://gitea.alexlebens.dev/alexlebens/docs/commit/41b3e1963ac50979392212313f0f7eb393d41ebe))


## v1.56.0 (2026-10-15)

### Documentation

- Auto-sync documentation infrastructure
  ([`fb682f1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/fb682f18e960b69b854b7a3fa184adfebb6ce311))

- Auto-sync documentation infrastructure
  ([`1aa3903`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1aa39033ff9298fb80a33511ea049e00c8303e5f))

- Auto-sync documentation infrastructure
  ([`e5c824f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e5c824fb22c4db78b7493175d5d8586fa71b6a3b))

### Features

- Add grocy
  ([`590cccf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/590cccf5e011cf27c085be47a5c2843ca33245d0))

- Add homebox
  ([`b1f29c4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b1f29c44b273249258a5a8681a9a9a435e0cb6ab))

- Update docs
  ([`cdc6ebb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/cdc6ebbd9fa7d5c06c6eb3611d208809151a3b83))

- Update grimmory
  ([`fa8b1f5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/fa8b1f5426b2ffe451efe016f60c496feaa80c16))

- Update lock
  ([`ceaeb8b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ceaeb8bdf93c2dd2402c55f02b26623447c5f811))

- Update probes to ps10rp and tailscale ps10rp endpoints
  ([`ae3a7b5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ae3a7b5d08b2f0405417206c1bb33518da500cd0))

- Update workflow
  ([`72c730d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/72c730d81336f408ddde14b01bf0727908f2479b))


## v1.55.0 (2026-10-13)

### Chores

- **deps**: Update dependency zensical to >=0.0.70
  ([`845fce3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/845fce32dad8d7bf91bc8ad2703acdd1f1172772))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.70
  ([`e1f9b24`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e1f9b2495365781e6f7afe87b5bd2b055e315a74))

### Documentation

- Auto-sync documentation infrastructure
  ([`083938b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/083938bc2472c5994ea08f0950519989d6ce0bae))

### Features

- Deterministic sync_schedules
  ([`354ea1f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/354ea1f6c9737c0ecd1ff37c29e148f8687198ef))

- Run docs sync
  ([`1ee8187`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1ee8187a5b46677a45019280c0210652f68fdce7))

- Sync docs
  ([`996a2c4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/996a2c444c23c991cdd94c49965d80252a711ca4))

- Sync docs
  ([`22fb3dc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/22fb3dc23faed7ddda2c5567ba6681726611cb88))

- Sync docs
  ([`2c344d3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2c344d3bacb28e162824f7be9c0ec633e8ce68ec))

- Update c endpoint
  ([`031f232`](https://gitea.alexlebens.dev/alexlebens/docs/commit/031f2321385adc4bb00ca660915debf1e6eb52ed))

- Update grafana operator
  ([`8d405e2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8d405e235de8a234d99415691969f5a4f9cb2263))

- Update to include the new c.s3 endpoint
  ([`ef93599`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ef93599a93dbd4ebc09e696c63e2077133194418))


## v1.54.0 (2026-10-12)

### Chores

- **deps**: Lock file maintenance
  ([`afb57ab`](https://gitea.alexlebens.dev/alexlebens/docs/commit/afb57ab70db4ae49f680e556c95119c6eab8c0de))

### Documentation

- Auto-sync documentation infrastructure
  ([`7d5dc79`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7d5dc79fa461e934683fce6c85431139375c2301))

- Auto-sync documentation infrastructure
  ([`0a3c9a2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0a3c9a2e91884dd4b400ee9107bfb4a97454877c))

### Features

- Update ractive resume
  ([`f5aec03`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f5aec038d58dcd127af33e184ed71e56fb875433))


## v1.53.0 (2026-10-12)

### Chores

- **deps**: Update astral-sh/setup-uv action to v10.3.0
  ([`371ebd7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/371ebd7c1a2e8bba5c012b8634f8262a38965629))

### Continuous Integration

- Publish tags
  ([`d9c2313`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d9c2313f5b6036203f01b7e56c1bc360147a264b))

### Documentation

- Auto-sync documentation infrastructure
  ([`7b2e70f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7b2e70f57a23ead05dd728498f4d6dc56faef976))

### Features

- Add hash to cache
  ([`27371df`](https://gitea.alexlebens.dev/alexlebens/docs/commit/27371df830458bc2faa2ecfad025a12de2c595d1))

- Update doc to include remediator
  ([`0640c27`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0640c275ca6d4416f8a46655529cd93b200150c3))

- Use common script to install extensions
  ([`7aa0c0f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7aa0c0f983c5a8346577910c52b91e5fedf71961))


## v1.52.0 (2026-10-11)

### Bug Fixes

- Formatting
  ([`057a5d7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/057a5d793a5d3ea0a37f33b3dec283edafb54a83))

### Chores

- **deps**: Pin actions/setup-python action to a26af69
  ([`9efcfb3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9efcfb3ff4f0486e92530ba52b09c7dc543c6a6a))

- **deps**: Update actions/cache digest to 55cc834
  ([`745578a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/745578ab23ec894d5a43d813085529eb4293b6cf))

- **deps**: Update actions/setup-node digest to 949feb2
  ([`7575eb9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7575eb9d9989fce998150e3f3878918c72904b19))

- **deps**: Update actions/setup-python action to v7
  ([`817f405`](https://gitea.alexlebens.dev/alexlebens/docs/commit/817f40513872d3cbee34e07a1bc04ca8ad7c0704))

- **deps**: Update dependency zensical to >=0.0.69
  ([`ad7b4ec`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ad7b4ecaf8046ad63626cf43432b0bfd643d84cd))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.69
  ([`8452a51`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8452a5104ad506e8692ba5c1b3690037f04e1f25))

- **deps**: Update niniyas/ntfy-action digest to 28b287a
  ([`dbdaa10`](https://gitea.alexlebens.dev/alexlebens/docs/commit/dbdaa100d219e898bea3572c1a39d44662fc1d0b))

### Continuous Integration

- Add concurrency
  ([`587b557`](https://gitea.alexlebens.dev/alexlebens/docs/commit/587b5572880406c9f3548dc7b25d84d4716c89b3))

- Add test renovate
  ([`7e4ab35`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7e4ab35a686ccf830e7d4f96e8f27e05876d13e4))

- Format with ruff
  ([`294ddc8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/294ddc8ccfa207438fce82e6548aae38a86b7a65))

- Remove job name
  ([`fb33981`](https://gitea.alexlebens.dev/alexlebens/docs/commit/fb33981a0989282d19e9aa4db1ce8ed90fd877d2))

- Remove job name
  ([`9561163`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9561163768b67d99d8cce71e38d05264b3771048))

- Rename
  ([`5d0dc61`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5d0dc613be072530a281abb2b5894596dbcec80c))

- Update precommit
  ([`2681a0e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2681a0ecb003c4f61c96230c1aa3f8b7c884be57))

- Use 0 fetch depth
  ([`355da23`](https://gitea.alexlebens.dev/alexlebens/docs/commit/355da23b9099a4bf4bc4b598769f0be1f1a7364d))

- Use builtin checkout
  ([`7be4663`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7be46632d4150a65cae4408ac807575add463a69))

- Use differnet method to do script testing
  ([`d95b34c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d95b34c70281ad5a9b1dc1e01eb08433147821e5))

### Documentation

- Auto-sync documentation infrastructure
  ([`16e2794`](https://gitea.alexlebens.dev/alexlebens/docs/commit/16e27944fd022cabf0a2b23ee433d01c49441aa2))

- Auto-sync documentation infrastructure
  ([`8073562`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8073562b3415345f9f2bd01f0eae4d1a0222cd84))

- Auto-sync documentation infrastructure
  ([`d905a72`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d905a72a78fc2c927ec32ccfa57f0eb1cc2686c0))

### Features

- Add test workflow and scripts workflows
  ([`d25a87d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d25a87d2e22c19ec393ecf2ec80b8e5048a085c6))

- Update docs
  ([`c52bca1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c52bca137ddcf2844e24c8e93a88709cd33e56db))

- Update docs
  ([`3286f64`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3286f644c864e9ed10d6536bb495e4645fcd4d5f))

- Update gitea docs, add workflows page
  ([`98af5a3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/98af5a3dfc86408ba83faa44ff0dbc46bb55c43c))

- Update mariadb docs
  ([`c7ff4df`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c7ff4df6386083422939842b89d32fcc870e60c3))

- Update unpoller
  ([`4a882e2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4a882e2ab0173ded66f9faf78cf9bdee86d555ec))

- Update workflow docs
  ([`966f3af`](https://gitea.alexlebens.dev/alexlebens/docs/commit/966f3afa465bc221a8130923156789179a642040))

- Update workflows
  ([`03724b3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/03724b3746b6c7fdd7b7ee83611a175e3b06d922))


## v1.51.0 (2026-10-09)

### Documentation

- Auto-sync documentation infrastructure
  ([`25c61f1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/25c61f1d1dad84faaf3a6b91395821f040be401c))

- Auto-sync documentation infrastructure
  ([`6dd71ef`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6dd71ef1fe78994757ad34076e9869ddf7c2e317))

### Features

- Update docs
  ([`521d135`](https://gitea.alexlebens.dev/alexlebens/docs/commit/521d1357df952492a4e0ee3defafb55163f0a31b))

- Update docs post garage recofiguration
  ([`915e0b1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/915e0b132951eb0e91da4f6d68a05fc278d72b4e))

## v1.50.0 (2026-10-09)

### Chores

- **deps**: Update dependency zensical to >=0.0.67
  ([`efd3181`](https://gitea.alexlebens.dev/alexlebens/docs/commit/efd318125fb3d35fccac258e352a7ade555e1743))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.67
  ([`cf717ab`](https://gitea.alexlebens.dev/alexlebens/docs/commit/cf717abf2063dd4edea1fb9b37aa54dd30f9f0ec))

- **deps**: Update python to >=3.14.8
  ([`9b3d16c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9b3d16c72250c80961eb5648f18f087269757aef))

### Documentation

- Auto-sync documentation infrastructure
  ([`e94a89e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e94a89ebea3202743944165b2330c15f1797338d))

- Auto-sync documentation infrastructure
  ([`ee72c86`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ee72c86d44e43142ea8ad20efdefd87a8bcc540a))

- Auto-sync documentation infrastructure
  ([`ab0a788`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ab0a788304ca3c68d9ab0535e07d009b3355485d))

- Auto-sync documentation infrastructure
  ([`b9cd08a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b9cd08aa7eacd176c503c118f4e949d80168daa6))

- Auto-sync documentation infrastructure
  ([`6be999a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6be999ae19d2df2dc923a087dbf659cf87a682ad))

### Features

- Add sol3 keyboard
  ([`510b34b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/510b34b9d07b7f1dbe009acc147fe0446a237b88))

- Update docs
  ([`435212b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/435212b2adbc82f631eccc793204695bb44af53b))

- Update docs
  ([`3bc7808`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3bc78080a735a4c553667ed6640309eb8b7f14ba))

- Update docs
  ([`b26e107`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b26e107aa2df04c0329370d5f6c4af062cb2fe15))

- Update eraser
  ([`cfe1559`](https://gitea.alexlebens.dev/alexlebens/docs/commit/cfe15598d5f1fa27672583f04c5f43dfe858b957))

- Update excalibur
  ([`1b79aec`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1b79aec5fd75a121930b0988114c920e52796f28))

- Update external-secrets
  ([`d703e59`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d703e5923f7e2a96f9950c1491d3e7e6ab49f25f))

- Update foldergram
  ([`0e8c696`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0e8c696af651ca327b7a3fe44f72f9cbddd2c9dc))

- Update freshrss
  ([`8b8193a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8b8193a1ad20d1122da3a0c5fdd3db7ea0baf2df))

- Update freshrss
  ([`8e57783`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8e577837116450b41ed24f4ac0c6de1324db9366))

- Update frigate
  ([`f3193ef`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f3193ef9f825726d9940c4b93f59c6dc2e4a1341))

- Update garage docs
  ([`f662d17`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f662d17ddcb5cf6fb2b72bbc9ff29b198c8d9c49))

- Update object storage docs
  ([`cc31fdf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/cc31fdf1234ea1caca27b0effa2450363cdc58ca))

- Update ps02sn garage docs
  ([`723c022`](https://gitea.alexlebens.dev/alexlebens/docs/commit/723c022503c216ae4bdba79231c328180aeea299))

- Update to inclide script description
  ([`3f13ecd`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3f13ecd736f3eb0b6286fd8c1972ff3a0b721cb7))

## v1.49.0 (2026-10-06)

### Chores

- **deps**: Lock file maintenance
  ([`369ad38`](https://gitea.alexlebens.dev/alexlebens/docs/commit/369ad3897dde92e79282771424fa8f55242c7496))

### Documentation

- Auto-sync documentation infrastructure
  ([`19d7908`](https://gitea.alexlebens.dev/alexlebens/docs/commit/19d79086369d01ada302e9250af32e16d3a35050))

- Auto-sync documentation infrastructure
  ([`5991ff3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5991ff303130b2ff722bc9d48f3fa987839dc309))

- Auto-sync documentation infrastructure
  ([`c74579b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c74579beb29ea179d7e7cd17358de9c1b71bfa28))

- Auto-sync documentation infrastructure
  ([`a88f336`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a88f3368c0d1427dc2792cd9641c870a0b6eb326))

### Features

- Update cilium docs
  ([`8e5ad1e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8e5ad1ee49574517097b6c48fa045fa8d8f178f5))

- Update coredns
  ([`82ae154`](https://gitea.alexlebens.dev/alexlebens/docs/commit/82ae1544f25d2d44825e85cb4e00e2a012f8cfb7))

- Update dawarich
  ([`91c2173`](https://gitea.alexlebens.dev/alexlebens/docs/commit/91c21736c139034f56c41eb6c9e19bfdf9f147ec))

- Update diun
  ([`1a30478`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1a304787c09a2e42edc25c2a14fe5c345963c701))

- Update diun
  ([`1215a7c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1215a7c12e3bafffe8e166d4f109412af368d025))

- Update dockerfile to chown dir
  ([`06f1861`](https://gitea.alexlebens.dev/alexlebens/docs/commit/06f186114d3eda65e9ac7ddad5b0e0ed39e16f0f))

- Update docs
  ([`07f97f2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/07f97f2a1bdc979b58f8c6c30dd95b920a7fed0a))

- Update docs
  ([`b207def`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b207def73ee72bc121cb45f51912db5b52929bd8))

- Update docs
  ([`a5d1339`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a5d1339b04cb5874b0615482538beca2e08caf84))

- Update docs
  ([`eecb81c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/eecb81caf0ec2d36549b98226faee8da0cca7344))

- Update docs
  ([`06eef08`](https://gitea.alexlebens.dev/alexlebens/docs/commit/06eef08d89698b9b939dafc17418aa0db21fecc6))

- Update docs
  ([`8ee3a10`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8ee3a10efa61ee451e5a933ed341bfd6d1d245ff))

- Update docs
  ([`0a737dc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0a737dc3c4eeeef6f38c09dd17722c2f49a47f52))

- Update donetick
  ([`3a60d4e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3a60d4e5b567a6558f251692e195bb01160f43dc))

## v1.48.0 (2026-10-04)

### Continuous Integration

- Use var instead of secret for topic
  ([`1fafe1b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1fafe1b203a108f7a8ec0269ad858eac95f7b6d1))

### Documentation

- Auto-sync documentation infrastructure
  ([`e8a508d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e8a508dea0e36e0745dabb28e19cd1dbe5eb34fd))

- Auto-sync documentation infrastructure
  ([`b2a12bf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b2a12bf1ff5376e97de3aba18eb3c5db978a607d))

- Auto-sync documentation infrastructure
  ([`8140e14`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8140e14e83c9126ea45055ff61e5699f8b402432))

- Auto-sync documentation infrastructure
  ([`c37df55`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c37df556d0d3fb32259ec164dee3d2b85eaad269))

- Auto-sync documentation infrastructure
  ([`af8dfbc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/af8dfbc5aac6316cd5e37e7906bea0eed6472b25))

- Auto-sync documentation infrastructure
  ([`3beeacc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3beeacc41188fc03c5eff1dbff781626b2777994))

### Features

- Update blog
  ([`ec1d2f7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ec1d2f783460725609adf11cd91dcb462d443c5c))

- Update cert-manager
  ([`6187711`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6187711d0b476675c28897ec904cb6082189c81c))

- Update docs
  ([`5e500d9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5e500d9932e148456a48591cca69430af750a257))

- Update docs
  ([`1dc8041`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1dc804187f562b9afff0407cd9a26b4a688b52d7))

- Update docs
  ([`1ba1e28`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1ba1e2882771847d329b57a323863be140c641f2))

- Update docs
  ([`f17271d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f17271d0c6d71559d32d076f848aa57a272f689a))

- Update docs
  ([`1aecf99`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1aecf9932a53d31c188a3bc59d27662f16764603))

- Update for trivy scan
  ([`e5bb555`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e5bb5558c67b351ca0c7614d6c23fc14dfbfcbd1))

- Update mediamtx
  ([`c16998a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c16998afdc3b945bcae0e5999bc08bf8bc768a96))

- Update mediamtx
  ([`261e3d2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/261e3d2718ab434a82411faf8754eb6f5007fda2))

- Update prometheus
  ([`c9d3aab`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c9d3aabb1d8ef8e34021f3a1648aaf9bf7aa6836))

- Update schedules
  ([`582f8a5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/582f8a5e3d152ab306f6a324e4dd5829b824cda3))

- Update thanos
  ([`7c9ecb8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7c9ecb8f28bef34e37aec41d2006d13f65c768f9))

- Update to lastest standard
  ([`310e322`](https://gitea.alexlebens.dev/alexlebens/docs/commit/310e3220ca0a0335b72f6b9a552af32ec78dba4d))

- Update volsync
  ([`8859896`](https://gitea.alexlebens.dev/alexlebens/docs/commit/885989606a4a9393dc46bf66ff56b696216cb241))

## v1.47.0 (2026-09-30)

### Chores

- **deps**: Lock file maintenance
  ([`8387eb7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8387eb71f942312efbc2dfebf6ae89cae3367b0c))

- **deps**: Update dependency zensical to >=0.0.66
  ([`ea87942`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ea8794206158bb8af82e00e5261128ba6d5562fe))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.66
  ([`65d0241`](https://gitea.alexlebens.dev/alexlebens/docs/commit/65d024148461a225474477dafd54e71a7341f493))

### Documentation

- Auto-sync documentation infrastructure
  ([`69d59c0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/69d59c03f163d843de2627ee8de42e562da9d62f))

- Auto-sync documentation infrastructure
  ([`63bfb07`](https://gitea.alexlebens.dev/alexlebens/docs/commit/63bfb07dcab3bb865b4956fad5b8ba04840fb033))

- Auto-sync documentation infrastructure
  ([`8aa7304`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8aa7304e1974337a2222fbea0fbc00e8cc2f6bd6))

- Auto-sync documentation infrastructure
  ([`bfcd68b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/bfcd68be3ad7ce99d42c916952ba06d6e685e245))

- Auto-sync documentation infrastructure
  ([`8ac1a29`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8ac1a292a2589f29e0eca9d9f170e7ec3f6d52bb))

- Auto-sync documentation infrastructure
  ([`44dc281`](https://gitea.alexlebens.dev/alexlebens/docs/commit/44dc2817f7830212e3a7a1803f176319a25f7875))

- Auto-sync documentation infrastructure
  ([`04937bf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/04937bf5475bf7535385a601140b17a355549c0c))

- Auto-sync documentation infrastructure
  ([`79e7343`](https://gitea.alexlebens.dev/alexlebens/docs/commit/79e734387ffa8e63f3bba21b2e1e276bf2e18842))

### Features

- Allow patch release on just chore commits
  ([`9ffa658`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9ffa658f32a877868f5988658350eb83ad575d00))

## v1.46.0 (2026-09-27)

### Bug Fixes

- Wrong catch on links
  ([`13949cb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/13949cbc5a3457b4c0ae78766403b1c9223bea26))

- Wrong refer to auth role
  ([`11389f1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/11389f19f2c2d85884e333b0f8b131acc98fcb45))

### Documentation

- Auto-sync documentation infrastructure
  ([`79b7661`](https://gitea.alexlebens.dev/alexlebens/docs/commit/79b7661b6e184ebca8e5029cd93b940e9e0cc5d7))

- Auto-sync documentation infrastructure
  ([`5e6bcb4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5e6bcb46ffd33915a76f0d3177ad9836f705842f))

### Features

- Add comment about tofu plan script
  ([`4bad04a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4bad04a23c2a1b321a9291fba72164c9090cedc2))

- Add migration guide
  ([`87c8a1c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/87c8a1cae15c4c448e56dc0c536460fbca21b25b))

- Add new s3 bucket provisioning guide and config docs
  ([`4294053`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4294053b30c8ff43790576b41cea646f009c8979))

- Refactor for tier names
  ([`7918327`](https://gitea.alexlebens.dev/alexlebens/docs/commit/79183277adf0b399791e06edee80875186b04bb5))

- Update object storage docs for standardized secret generation
  ([`a97738d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a97738d46be869bf9054fa3bb616a2424ddf2dfd))

- Update schedule script for new s3 type scheudle
  ([`619b521`](https://gitea.alexlebens.dev/alexlebens/docs/commit/619b521bc3ac63b36db0fb154e8fe3b458e90672))

## v1.45.0 (2026-09-26)

### Bug Fixes

- Wrong image path
  ([`a52de56`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a52de5644ff57dad4ce8e4408c95b0a8c6281085))

### Chores

- **deps**: Update dependency zensical to >=0.0.65
  ([`709a485`](https://gitea.alexlebens.dev/alexlebens/docs/commit/709a48596d8a7bb55352e9301e9507af5c2bf947))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.65
  ([`f2036e2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f2036e2c880c3361f42b1b57e7a628f611cf3871))

### Documentation

- Auto-sync documentation infrastructure
  ([`a28470b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a28470ba12a83858167bf6cd04d98e1fdf4af474))

- Auto-sync documentation infrastructure
  ([`66dfce8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/66dfce853530fac4f439b0587431be9e099f2f74))

- Auto-sync documentation infrastructure
  ([`71f64ab`](https://gitea.alexlebens.dev/alexlebens/docs/commit/71f64ab14f0d442046512c6da20763439a148b0b))

### Features

- Add cards to index for better navigation
  ([`349eb00`](https://gitea.alexlebens.dev/alexlebens/docs/commit/349eb0063f57e193882a3f739c228ed9a06eebd1))

- Add config docs for the synology
  ([`3c4758e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3c4758e0fc9ef29d32674d95b7e22f6156786129))

- Add logos
  ([`97f14fd`](https://gitea.alexlebens.dev/alexlebens/docs/commit/97f14fdd2465e6e7c3b5d789b23e2419f1e91771))

- Add pd05wd applications
  ([`20cd85c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/20cd85c6844dfec72f3c811980bf17901938aee5))

- Add ps02sn applications
  ([`e3aefde`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e3aefde4c5b76c1eb596c8e0de56f11d4ee08fd6))

- Add ps08rp and ps09rp applications
  ([`09311c1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/09311c1571d28d3172052e94eca79deaf0b6f6e1))

- Add ps10rp applications
  ([`a3ed0d2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a3ed0d25566c435ad07e96ff25e34885a8568b0b))

- Adjust scripts to nested application folders
  ([`223ee97`](https://gitea.alexlebens.dev/alexlebens/docs/commit/223ee9790434dda3a74d477608a7056b2f35569b))

- Create config section of infrastrucutre
  ([`b6b479e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b6b479e6da78bd17cc2bae8461935cac1ef6492b))

- Handle scripts folder
  ([`3f124a7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3f124a798248b652b0e93f494daec773e475dbd2))

- Move apps to cl01tl subfolder
  ([`8552561`](https://gitea.alexlebens.dev/alexlebens/docs/commit/855256153c2c17419107da99c1a15d9dbf5ec9ff))

- Move schedules to subfolder of infra
  ([`868970b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/868970bba201526fc0bc2b18ac06744c25f2fac0))

- Update app docs with new schedule script
  ([`28cafe6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/28cafe6941c81232c0b5a159bb541102e298edfe))

- Update lock
  ([`58f6b86`](https://gitea.alexlebens.dev/alexlebens/docs/commit/58f6b8659f66e952b4247c91e0c4ebe03ec4fa79))

- Update schedules from script
  ([`3892b01`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3892b0196c948221322d768dc611006ffaa80f18))

- Update webcrapbook
  ([`28fa6b4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/28fa6b405028de2581d3f7d7e6d5c5f426ccd38a))

- Use root path for image
  ([`8e9373b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8e9373bb7b99150c5b400ec7d9cdeaca18aa8306))

- Use root path for image
  ([`c16719b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c16719b9a5b64e0a907f003d7c83861468b362a1))

- Use root path for image
  ([`89522cc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/89522cc72304d38d3c89689af27cc5ce4b68e8f7))

- Use root path for image
  ([`d3540bf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d3540bfbf14d8b580a627837aa928d7e528dd6f5))

- Use root path for image
  ([`36d9294`](https://gitea.alexlebens.dev/alexlebens/docs/commit/36d929429c3820e562d50531e1737dcd3c7a624c))

## v1.44.0 (2026-09-24)

### Documentation

- Auto-sync documentation infrastructure
  ([`192d1c3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/192d1c38859744fe4375daeaad53eaa64cc6a857))

- Auto-sync documentation infrastructure
  ([`86c91d7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/86c91d7e0788a0882da2045a6f2f48f124e7817f))

- Auto-sync documentation infrastructure
  ([`09bd4a0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/09bd4a066a4bb40600cf43618765f9b95aa1df8c))

- Auto-sync documentation infrastructure
  ([`af11a62`](https://gitea.alexlebens.dev/alexlebens/docs/commit/af11a62601f1ddb2698868b47c55efa185f49488))

### Features

- Add webscrapbook
  ([`3d59d63`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3d59d63aabf18ef5f4903c1cf34a318a422df49d))

- Move memeos to docs
  ([`09ab231`](https://gitea.alexlebens.dev/alexlebens/docs/commit/09ab231c9c4a4156ecdaa063ee548c6ceb5b7f7d))

- Update memos
  ([`52ad3c3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/52ad3c3a57216415c4ab911aebaee3cd8a57b6e2))

## v1.43.0 (2026-09-23)

### Documentation

- Auto-sync documentation infrastructure
  ([`8d263b0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8d263b06592bfc0cb4d8a49dba052e0694b7757a))

- Auto-sync documentation infrastructure
  ([`fd73777`](https://gitea.alexlebens.dev/alexlebens/docs/commit/fd73777ec71590b8699573eb0ad25bc5c6c0071d))

- Auto-sync documentation infrastructure
  ([`7e8f7fb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7e8f7fb468e1da506be36b6f70c5dc6e8a433e18))

- Auto-sync documentation infrastructure
  ([`1333ff6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1333ff6eb17aaf979f6ce6c5d590c7b99fb455ae))

### Features

- Add memos
  ([`16b13d1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/16b13d1e8ab1e3c69ec3def14c0b8a3a41afc352))

- Add webscrapbook
  ([`2e11358`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2e11358648662c702734fb003800c7e0e1ebb2f2))

- Update logo name
  ([`9ac68d0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9ac68d008789fd7aad4b8855053e605f98895c5c))

## v1.42.0 (2026-09-23)

### Chores

- **deps**: Update astral-sh/setup-uv action to v10.2.0
  ([`9d4a97c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9d4a97c1ea75077e165c2e05a7e72e541e31fe56))

- **deps**: Update dependency python-semantic-release to v10.7.0
  ([`8e39630`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8e39630a08dd723949594e3bd8cc50ad6737ca66))

- **deps**: Update dependency zensical to >=0.0.63
  ([`049f822`](https://gitea.alexlebens.dev/alexlebens/docs/commit/049f8226a3a6bf31047f56f3ada6a845d6f81170))

- **deps**: Update dependency zensical to >=0.0.64
  ([`115c01c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/115c01c433128a52db6bde4e89ebde86236b50d9))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.63
  ([`7446a12`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7446a127067e3f9944dbb7da5b7ef7b4d47dc43a))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.64
  ([`db6a681`](https://gitea.alexlebens.dev/alexlebens/docs/commit/db6a681f0703dbef368965c18086b3015d394784))

### Documentation

- Auto-sync documentation infrastructure
  ([`2c91da1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2c91da1ecea394513eeb6b54595c454b7acb4c72))

- Auto-sync documentation infrastructure
  ([`833fd37`](https://gitea.alexlebens.dev/alexlebens/docs/commit/833fd37e3d6c5083a99675944f75a452a7c57512))

- Auto-sync documentation infrastructure
  ([`fd1e56e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/fd1e56e1484891499d345a90d3a26e37b8db75e0))

- Auto-sync documentation infrastructure
  ([`cf8fb27`](https://gitea.alexlebens.dev/alexlebens/docs/commit/cf8fb275b9d88256af5c068ce54099660bb6ddba))

- Auto-sync documentation infrastructure
  ([`79a2293`](https://gitea.alexlebens.dev/alexlebens/docs/commit/79a22935bfdd0122bc25d05e93645cd4653ac546))

- Auto-sync documentation infrastructure
  ([`b17677d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b17677d45993be34160b3c0a81bea9cca3dc4ced))

### Features

- Add clean rook script
  ([`8851a08`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8851a088bd17897d07621098514c9c85d973b9bf))

- Add Code Snippets section
  ([`0fe4332`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0fe4332b4483b3a6122c4ba3e7af8d5dced11065))

- Add dark logo
  ([`8983573`](https://gitea.alexlebens.dev/alexlebens/docs/commit/898357397501854c77ad6b9b81401bf810c589ad))

- Add list all images
  ([`ee160cd`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ee160cd3ff2fd2ff6152ccf2511698422d61f0a2))

- Add mealie
  ([`f7e1f50`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f7e1f502a11b974fd0cfd6b1beee865f5afaf52b))

- Add open archiver
  ([`df8c19c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/df8c19c8e8351d4491446add3556156feb04e593))

- Add pigallery2
  ([`e3b8f23`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e3b8f23d9711875b99eadaa4deda8a0d363be3b1))

- Add thanos for metrics storage
  ([`8b2107b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8b2107ba8e0f0a4f8ceebdc01dc222fd36b13629))

- Change shelly plugs
  ([`ac91b75`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ac91b75a089243a08e1dbc2ca6dd0bda1219fbdb))

- Update foldergram
  ([`eb855f6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/eb855f67523a2cd05d8084d3cf86851a9fd5b9da))

- Update links
  ([`00edff7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/00edff79ae147a36fdf06f3d862df44ad54d3275))

- Update shelly plug
  ([`f661f32`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f661f32758b187f7ed8a323aa9b10a358825ff13))

- Update shelly plug
  ([`69e5950`](https://gitea.alexlebens.dev/alexlebens/docs/commit/69e59503c769515578241084ac7a7a0015c2dd7e))

- Update storage
  ([`ad5274d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ad5274d42e8fe550f2dff8765d2cfe9c02f6531d))

## v1.41.0 (2026-09-20)

### Documentation

- Auto-sync documentation infrastructure
  ([`78f5bf6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/78f5bf6b14b91794a60a39bc6dc702d55d44cc60))

- Auto-sync documentation infrastructure
  ([`d195f1c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d195f1cd7445739f820b9d4a0fb6ad2a5d8a1e22))

### Features

- Add affine
  ([`6c64c4a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6c64c4a66d96f262b4d2129eac7786ed3da462ed))

- Update sources
  ([`7ff76d5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7ff76d52749bdd87fc8bfac1b4897ef13b8eb43c))

## v1.40.0 (2026-09-19)

### Continuous Integration

- Add extract resources script
  ([`97632de`](https://gitea.alexlebens.dev/alexlebens/docs/commit/97632de9f2a92fa865caecdeec09d1c3b4893516))

- Add validate docs script
  ([`044eb6b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/044eb6bc5a7a0f574483b1e9e0c7a394bcb020ca))

- Formatting
  ([`349ab36`](https://gitea.alexlebens.dev/alexlebens/docs/commit/349ab364c5552cef80ac153bc48198f4e390e34a))

- Rename, add schedules to app docs
  ([`285618c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/285618c4eb854ababa21095123b624cd68213004))

- Rename, add validate script
  ([`bbb1949`](https://gitea.alexlebens.dev/alexlebens/docs/commit/bbb19497a56b664b88fc37415a41116bd5b7a4dd))

- Support callable
  ([`19e4e6b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/19e4e6bc6508cc6ce5effce305461a214f2b7960))

- Use scripts and test-build as prerelease workflows
  ([`905da12`](https://gitea.alexlebens.dev/alexlebens/docs/commit/905da1263b0d679717da8922b3847874e2fb0237))

### Documentation

- Auto-sync documentation infrastructure
  ([`ed77c4d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ed77c4d7ab9633c69c2d6e42a96ceb799b852eb9))

- Auto-sync documentation infrastructure
  ([`6b59dfb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6b59dfbe0e6d40275dde79b040859ed8ffdf255c))

- Auto-sync documentation infrastructure
  ([`1167853`](https://gitea.alexlebens.dev/alexlebens/docs/commit/116785377f9f849b825b694f9fbd6f118e95483a))

### Features

- Add diun
  ([`32b8e17`](https://gitea.alexlebens.dev/alexlebens/docs/commit/32b8e17574def14d984fae31c2297dec961d03ff))

- Add subwave
  ([`6882f56`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6882f56a9d9ea42030b666742ad5b06ec511febc))

- Update audiobookshelf
  ([`f087093`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f087093d620841f43a969abbf3c8d5363367c2bd))

- Update diun
  ([`8b4ad20`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8b4ad20d1177791314bfe75039d2736b37a5fee9))

- Update docs for argocd
  ([`f5fea44`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f5fea441fb4832c5130b8664a9febd2c0826803d))

- Update docs to latest scripting automation
  ([`d2c2882`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d2c2882c9fdfae08afda45fcb866a32c5f0ec6a5))

- Update external-dns
  ([`ac223c0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ac223c0b509acb16e05a9e80debd267cafc83abb))

- Update lock
  ([`a73e502`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a73e50253187bebdff723a538f9ac4d561aab190))

- Update n8n sandbox
  ([`742d20e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/742d20ea6c3977dbf3fb6cea5db009118ec40b0b))

## v1.39.1 (2026-09-17)

### Bug Fixes

- Hidden logo on dark mode
  ([`d22db74`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d22db748644c2dc3bebb33b59284004c650a6baf))

### Documentation

- Auto-sync documentation infrastructure
  ([`1889537`](https://gitea.alexlebens.dev/alexlebens/docs/commit/18895378e2c37aded6c0baeeb516956e8054e387))

- Auto-sync documentation infrastructure
  ([`56bf264`](https://gitea.alexlebens.dev/alexlebens/docs/commit/56bf264fa57ddfa7077451792437c5a671ee7a53))

## v1.39.0 (2026-09-17)

### Bug Fixes

- Wrong ref
  ([`406efbd`](https://gitea.alexlebens.dev/alexlebens/docs/commit/406efbd45df0471c338ffdf9f6b50e3ef11c753c))

- Wrong ref
  ([`64fdd08`](https://gitea.alexlebens.dev/alexlebens/docs/commit/64fdd08936ab123592400669b60da6cab917fc1a))

### Chores

- **deps**: Update dependency python-semantic-release to v10.6.2
  ([`d65d186`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d65d186d52849e60bf3b5cd5b1abf421a3b13c80))

- **deps**: Update dependency zensical to >=0.0.62
  ([`f57a767`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f57a7676a78d2dde7dab8d05b42a3323ca59625b))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.62
  ([`3a72b61`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3a72b61da78374945c3409f48fdfe3b7cb4131c1))

- **deps**: Update docker/build-push-action action to v7.4.0
  ([`e0c7aaf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e0c7aafe7c08a3a9f513b749aaacf187d097ecf4))

- **deps**: Update docker/setup-buildx-action action to v4.4.1
  ([`58c6f73`](https://gitea.alexlebens.dev/alexlebens/docs/commit/58c6f73583153baecd25c643da9c7548ff8ba1c5))

### Documentation

- Auto-sync documentation infrastructure
  ([`802e73a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/802e73ad3a2f2b78b6bdf59d7bc11a5f8dad0a08))

- Auto-sync documentation infrastructure
  ([`41ba041`](https://gitea.alexlebens.dev/alexlebens/docs/commit/41ba04127a695ab33a60bc1f57fd5ae8e700d35c))

- Auto-sync documentation infrastructure
  ([`cf7aa8f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/cf7aa8fe22d1819d7d91216250afcae81bbbc31f))

- Auto-sync documentation infrastructure
  ([`f09c6c7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f09c6c7015322081edaea03c5285778a1a824b07))

### Features

- Add dark mode logo
  ([`5128421`](https://gitea.alexlebens.dev/alexlebens/docs/commit/512842114c4b3076772f06b32c0efcf39c275cce))

- Add dark mode logo
  ([`1a9c6d4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1a9c6d4c77b73c9718ce3f9680c8dbafddb79b61))

- Add dark mode logo
  ([`11582d4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/11582d42cd8e5136abc70d1045cf2b02c0ffc1a5))

- Add dark mode logo
  ([`26af143`](https://gitea.alexlebens.dev/alexlebens/docs/commit/26af1432e5b1246dcb983a825c400ca2ca4bea76))

- Add dark mode logo
  ([`74ad0c4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/74ad0c4910493f68fcd96f3627819e0776bdd676))

- Add dark mode logo
  ([`8a76e73`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8a76e73c7af62924a85166aedba78945d102afc3))

- Add dark mode logo
  ([`24a376f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/24a376f7cc8a6853deb79f17174bd389dd0e5a62))

- Add dark mode logo
  ([`eae93e8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/eae93e865fd9e8978113c85034df052b943f68ad))

- Add dark mode logo
  ([`a6add1a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a6add1a80eb9c146ba5e7e65b75313c9f2bdd7f5))

- Add dark mode logo
  ([`263419d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/263419d15fef4425f938b91b957cdb9608f4d2f4))

- Add dark mode logo
  ([`a26ad45`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a26ad4545f95cf1ac8b1bec3b75a14862e06bb64))

- Add dark mode logo
  ([`4544a87`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4544a87b992a03ce18f06b89c378e74222ac2c32))

- Add dark mode logo
  ([`30f5ab0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/30f5ab0c90045b83f8e05a614838520d4e330452))

- Add dark mode logo
  ([`2721bdc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2721bdccb8633abf4d74306bd118ae206c93d86b))

- Add dark mode logo
  ([`13446d4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/13446d48fb27b81eaf221c13b11aaf18fe4eec6a))

- Add dark mode logo
  ([`9061959`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9061959efa51844190651638f12276b8f9c30536))

- Add dark mode logo
  ([`4a1569f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4a1569f7faa8a1e65f934e58b5c5c755d65c5672))

- Add dark mode logo
  ([`934300a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/934300a4e52fcf71049dc8c2b707eea52aea9c95))

- Add dark mode logo
  ([`46d5950`](https://gitea.alexlebens.dev/alexlebens/docs/commit/46d5950f51160b489c5ffe8de41c73496f8c1458))

- Add dark mode logo
  ([`efb0cd3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/efb0cd34032b3ad82250fc9f63e73dd537c58e30))

- Add docs for helm charts
  ([`743d23a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/743d23afcaaadde1931236d41c9eca54d7903437))

- Add donetick
  ([`0bc5f42`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0bc5f42b568757fa0a767911b72d76dce934335a))

- Fix naming
  ([`3945628`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3945628e8361bb0755c8fe150a4032ed66cbf2d2))

- Prettier format
  ([`508987d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/508987ddaf631e832721ce14eab4cca233d2df5b))

- Rebase
  ([`5a4ebb8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5a4ebb86289e46ec387025827e55cfa5f2f66608))

- Update blackbox
  ([`ee45c26`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ee45c2657fed9f05cb872c2e8ca3644f7d239f10))

- Update docs
  ([`49d7b22`](https://gitea.alexlebens.dev/alexlebens/docs/commit/49d7b227e0590d929c75a40a826dcec732f74750))

- Update docs
  ([`790f314`](https://gitea.alexlebens.dev/alexlebens/docs/commit/790f3147910b35595539ff2e741205ded984684b))

- Update docs
  ([`6c8a376`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6c8a376116022771b9658be26c46c8d0aa5e77e2))

- Update librechat docs
  ([`1cfe3f0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1cfe3f020e027d37bb6235166f16164142b8a470))

- Update lock
  ([`4b86725`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4b86725f4b351001a09d1625dfc6c36b76035c72))

- Update lock
  ([`f859683`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f859683c43cedc1bb1ab57ea84e2e80721e9373e))

- Update mongodb operator
  ([`337ddfc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/337ddfce930747959caa0f354ae12908d8686ba3))

- Update ollama to indicate litellm is now used to route
  ([`310dec1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/310dec18156018b07fcff2a1e4987b5b1d256674))

- Update prettier format
  ([`140ef96`](https://gitea.alexlebens.dev/alexlebens/docs/commit/140ef967bba24c881d0f499845eb54458cc61081))

## v1.38.0 (2026-09-13)

### Chores

- **deps**: Lock file maintenance
  ([`6ad18b9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6ad18b922bf85c2af84d4637a1bb21627271337f))

- **deps**: Update astral-sh/setup-uv action to v10.1.0
  ([`f89760b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f89760bc72b645375c9c3fd3a0dd32702e1cc66c))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 08abfb6
  ([`1877cc7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1877cc77a5a2c23c02c3d4935b4c3fbea720798a))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 2e07bc2
  ([`b8d6a05`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b8d6a0565ecd8652347874f619fbd2e85cb0d2b5))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 6888149
  ([`2f9a5cb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2f9a5cb25401e9041922bf9eb229ce2e48d8130b))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 9327fbe
  ([`76373c7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/76373c71b60a0acd67c21e322a43392db4feb35b))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 965b516
  ([`63d2df6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/63d2df61730397cedbe3ac0bc045e095af3a14ee))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to bacd588
  ([`85f549e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/85f549e2be835497ff5e748ce94adf647d22b5af))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to d0348ac
  ([`9bdf249`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9bdf249e8ce0ef4eba45cc1a7f431a303a1a15b7))

### Documentation

- Auto-sync documentation infrastructure
  ([`9a29741`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9a29741688dbc509f84f616497cda5d35823caae))

- Auto-sync documentation infrastructure
  ([`50cc6ec`](https://gitea.alexlebens.dev/alexlebens/docs/commit/50cc6ec187f6bb7d922eb71b92ef1c1d57db5631))

- Auto-sync documentation infrastructure
  ([`c801452`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c8014527d199743496f78c04824e960af662a976))

- Auto-sync documentation infrastructure
  ([`e15dec7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e15dec7dd047c5476ffde832166996dbe0152af0))

- Auto-sync documentation infrastructure
  ([`b68415b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b68415b97e8cc45dd69ed4d493fc247fd2cd9f2e))

### Features

- Add bentopdf
  ([`acb2dc8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/acb2dc8be53618ae0f447518992d69c8972ae0bb))

- Add note on notifications
  ([`31b9d33`](https://gitea.alexlebens.dev/alexlebens/docs/commit/31b9d332902027e924a8ffe3ea1bba9589a3c502))

- Add pixelprobe
  ([`9d1b303`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9d1b30382385de6d4c39114504dd3cb6bd667890))

- Rebase
  ([`be08f72`](https://gitea.alexlebens.dev/alexlebens/docs/commit/be08f72230472d5c0425f4d3f0d56adf0a5413ae))

## v1.37.0 (2026-09-09)

### Chores

- **deps**: Update dependency zensical to >=0.0.60
  ([`1cace0f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1cace0f6cb763d97aca4000bafc6f99e43113833))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.60
  ([`2c6d2b2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2c6d2b2ed547f497166b49d284ec2279c116dd18))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 165fdc4
  ([`6773a2a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6773a2aac5eac08823ea1d13bf84620bd170c806))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 1f28f1c
  ([`95ab2d6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/95ab2d6de97e9508e08208d04257ba928e85eeeb))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 5fc3954
  ([`47167bb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/47167bb6163bec3ace2da47db4455387a35947ce))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 6d08f28
  ([`fad72fb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/fad72fb19232966c70728eed70a09de3fbfed4ac))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 890b854
  ([`0cd472d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0cd472df86a4e85a24891155c143aa4721d2e123))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 8adbc16
  ([`dab396d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/dab396df10401ea36c7dc98cb1ca286ea1b229c5))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 9191c8b
  ([`97af20d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/97af20d3aeb264e9cc85dc39b8152b54b04cf025))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to acee74a
  ([`8ef350f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8ef350fb76d8ceacca25ac3e47c99ac080405d60))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to c6425a7
  ([`ff74871`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ff7487124e0894953530ff5c02c69df9fcba7d54))

### Continuous Integration

- Add changes files under docs for commit
  ([`2fc4b78`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2fc4b7802f990a8826cef02e44cd84be7e5478da))

### Documentation

- Auto-sync documentation infrastructure
  ([`7951b27`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7951b27bf9489f32646b86be87aa5dfe3d872c51))

- Auto-sync documentation infrastructure
  ([`f7a8c4c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f7a8c4cb1900e51886827bbb9da78fa3da2f74c6))

- Auto-sync documentation infrastructure
  ([`d26dff4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d26dff4acd4f5a57cbefc72307cefafa50658a16))

- Auto-sync documentation infrastructure
  ([`cb1e105`](https://gitea.alexlebens.dev/alexlebens/docs/commit/cb1e10506f63107e05955374be0d019c7acc4ed3))

### Features

- Update docs by script
  ([`bb15225`](https://gitea.alexlebens.dev/alexlebens/docs/commit/bb152259cda0c24cbef16db943e19d471bf87449))

- Update images
  ([`c1430fc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c1430fcdacc8c472c0f9299ded1487cdad471f24))

- Update n8n docs
  ([`828f58d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/828f58ddcb78b772750649704afc48e0f12786a1))

- Update postfix
  ([`cc5b035`](https://gitea.alexlebens.dev/alexlebens/docs/commit/cc5b035326547cac1b30d9ce2cf632e9938cdda7))

- Update schedules from script
  ([`4b443ff`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4b443ff4d1ddf60279e0f2ab3410c646842b4d09))

## v1.36.0 (2026-09-07)

### Chores

- **deps**: Lock file maintenance
  ([`93492f3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/93492f3fe399dd9b138bf2e5b37de0871c199559))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 4f97274
  ([`0b1aa78`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0b1aa78313defeafacf331cf4a058028b02f60bf))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 53519ec
  ([`2187698`](https://gitea.alexlebens.dev/alexlebens/docs/commit/21876986fb3bdf1024a711482e77675ad1f4538c))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 76b1bc6
  ([`a9866b2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a9866b2197a7f9fff1cf195235b2e5869025ca86))

### Documentation

- Auto-sync documentation infrastructure
  ([`a0aede7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a0aede79b392815267cd2898a5c3b5e648c6233a))

- Auto-sync documentation infrastructure
  ([`3230d23`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3230d2395f9b9896e0b2c42969f42ba02084f967))

- Document n8n sandbox and ollama integration
  ([`5c0ba85`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5c0ba85b448a3d4ca0d39483f05d7db9f83ddaea))

### Features

- Add new docs for apps
  ([`aef2aca`](https://gitea.alexlebens.dev/alexlebens/docs/commit/aef2aca5e631736208ee251ecc1b62d5b029ab31))

- Remove docs for removed apps
  ([`2797c3e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2797c3e5bc8313b5faf0f1099a634fd4105001c9))

- Update docs by script
  ([`dab94bc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/dab94bc640e99b5f5131a6855945b19cecf7a779))

## v1.35.0 (2026-09-07)

### Documentation

- Auto-sync documentation infrastructure
  ([`e05da7c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e05da7c966f51fb2647e5767c54cda8cab3b7b97))

- Auto-sync documentation infrastructure
  ([`d7baa9c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d7baa9c464a434e05357dd973b0dde7d669ccb9e))

- Auto-sync documentation infrastructure
  ([`232f33d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/232f33d040342520cf7c7cdc21d4061d74eb758a))

### Features

- Add n8n
  ([`be4f450`](https://gitea.alexlebens.dev/alexlebens/docs/commit/be4f450feecbc4a11389b4e9899e7040bef737a1))

## v1.34.0 (2026-09-06)

### Documentation

- Auto-sync documentation infrastructure
  ([`335a5a9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/335a5a9fee4759546c3ba3382185ef61c6dec085))

### Features

- Update eaton docs
  ([`62bf0b6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/62bf0b607c974561e2bdffae2013933bbb3af3ca))

- Update eaton docs
  ([`b0a4280`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b0a4280e977ce0fb216d5a37c3663558fac59f40))

- Update extensions
  ([`ab07807`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ab0780703c3a6f17fbc95d5b83948efc034b2b8d))

## v1.33.0 (2026-09-05)

### Documentation

- Auto-sync documentation infrastructure
  ([`6acfb00`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6acfb0022bd60100909fcf4757903c04bf84f086))

### Features

- Update dashboard
  ([`601b981`](https://gitea.alexlebens.dev/alexlebens/docs/commit/601b981c28b4ea1f0c6a7e7d7178857105de540e))

- Update name of ups
  ([`e1f78d1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e1f78d145449fe6be206cfcbda78817d3d82eeeb))

## v1.32.0 (2026-09-05)

### Chores

- **deps**: Update dependency zensical to >=0.0.58
  ([`df489d3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/df489d367420a1bc16c44bb72c274eb1355d5981))

- **deps**: Update dependency zensical to >=0.0.59
  ([`9382e62`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9382e622d92caf81a10d959d7c092444cfa1d462))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.58
  ([`7b65907`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7b6590749db8499ad9a25a54c93341c078893d0a))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.59
  ([`d6ae3f1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d6ae3f1b7ed3043b9df53fc87391427e8a925d57))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 05ea584
  ([`e9db309`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e9db3095a8562ff299efb7d836250ce669fcb08a))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 0ab47fb
  ([`c7cdecd`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c7cdecd84de8e7818abacb20b01cbf66fe473870))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 0b1544a
  ([`4a0493b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4a0493b0109ad66b8bac4aadf89f28caf9c5f0cf))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 17e84d9
  ([`5e697d8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5e697d89a98dcaead06fa4fcef842985edb8ec96))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 2897bb2
  ([`8550ede`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8550ede760da28516c4abcb929ebee7723ae9143))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 2c10dbd
  ([`9aae596`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9aae596eddc4c13544f02024378833439e809365))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 482b43f
  ([`7aab4e5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7aab4e588845e78a224703f5251b98b08c7a4547))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 4e10f76
  ([`8c15b1e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8c15b1e0d27fe81ba5e7dfad5ba292f6257a569c))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 5bddbec
  ([`77753e3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/77753e3ae72eea53c019483c710babe005a1aab9))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 8f66b39
  ([`a23268e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a23268edf76081191e38242f530aa93e8ba0bee3))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 94230bf
  ([`00e5b3a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/00e5b3a291685279aa5d0447ee915e08f06a7ffc))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to b1a2260
  ([`6ed1fb3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6ed1fb363754e107c938b96583a208565dfb2159))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to bacea2f
  ([`8a06bed`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8a06bed05f1c7d43cbd2e2aa2e6d4321fc4d0624))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to c9df839
  ([`cacacc5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/cacacc5009fce09e04efc560af494e7ada6deb9a))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to f91ff6a
  ([`d4689f8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d4689f89f2d957ece8aa269a07537e894dc04689))

### Documentation

- Auto-sync documentation infrastructure
  ([`42a8f03`](https://gitea.alexlebens.dev/alexlebens/docs/commit/42a8f03e96ccf56216e4b9bd8caa278c103d4d21))

- Auto-sync documentation infrastructure
  ([`4240a45`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4240a4565f2ce90448ba4e960de2789d5fc07669))

- Auto-sync documentation infrastructure
  ([`d8b9df8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d8b9df8bf24d7321358dbd3488e63aa580a5492c))

- Auto-sync documentation infrastructure
  ([`899212f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/899212f10b58f3d0fa24b50e579eaf9af0dda4e1))

- Auto-sync documentation infrastructure
  ([`5de4d1b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5de4d1bdd8ca567be3c1ef1c785b98ad6c68ce01))

- Auto-sync documentation infrastructure
  ([`94390af`](https://gitea.alexlebens.dev/alexlebens/docs/commit/94390afc2ed315e4f1159114b16854f211bc0d91))

### Features

- Add docs on nut for other servers
  ([`938e862`](https://gitea.alexlebens.dev/alexlebens/docs/commit/938e8621e95cd9f20d177342964868a98fb5770d))

- Formatting
  ([`114332c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/114332c8b6a6268b5acbcc7367c8462e2d0c58b3))

- Update docs on the eaton for new nut-server management
  ([`af32dff`](https://gitea.alexlebens.dev/alexlebens/docs/commit/af32dffd340a2aa13e56b727b23b5038555a2bff))

## v1.31.0 (2026-09-01)

### Bug Fixes

- Update lock
  ([`4122b4c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4122b4cdb3c122c8f847d36246634023c467ea57))

### Chores

- **deps**: Lock file maintenance
  ([`06fb985`](https://gitea.alexlebens.dev/alexlebens/docs/commit/06fb9853a251abdc0180baec68e8d26b89a5ab93))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 291b819
  ([`e83df38`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e83df3829eae512a9a8b3d8d5ecd735d21ad5611))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 3caf4d4
  ([`fb7b6a0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/fb7b6a04767770fbb8c6190b7135f755adcc0147))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 6922c73
  ([`dd5cc81`](https://gitea.alexlebens.dev/alexlebens/docs/commit/dd5cc818e7f6dd6698d35c6e007cf2c63d5aa125))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 778ff1b
  ([`2261187`](https://gitea.alexlebens.dev/alexlebens/docs/commit/22611879ca2040d2406ab21a77179cb6f95d06e9))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to cf5336c
  ([`af4fb79`](https://gitea.alexlebens.dev/alexlebens/docs/commit/af4fb7975a85f57191c3bf09ae54bbe9c41c5ceb))

### Documentation

- Auto-sync documentation infrastructure
  ([`16e643a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/16e643a250f7f6c38691079c11594e6de6c07d99))

- Auto-sync documentation infrastructure
  ([`41f2e96`](https://gitea.alexlebens.dev/alexlebens/docs/commit/41f2e9634f7cf87ebce839399423200bb0df73da))

- Auto-sync documentation infrastructure
  ([`bbfcf69`](https://gitea.alexlebens.dev/alexlebens/docs/commit/bbfcf6944e3b22cd37f3bee68bc714f2deaeaa5c))

- Auto-sync documentation infrastructure
  ([`f55f5c4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f55f5c47aa2f4c6d0caa218a80083aca9f62f323))

### Features

- Add image of homelab
  ([`600b807`](https://gitea.alexlebens.dev/alexlebens/docs/commit/600b807dba2e3bfa9851f3498970ff49c23742bc))

- Merge
  ([`5bb484b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5bb484bb6df27019337f0859e2cd6f0033bddf99))

## v1.30.0 (2026-08-29)

### Documentation

- Auto-sync documentation infrastructure
  ([`029171f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/029171f89d288b5c662774b8315dbdf974e12590))

### Features

- Spell check pass
  ([`d978be0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d978be029f2bc2a5ef7e74948b03ab8102785912))

## v1.29.0 (2026-08-29)

### Chores

- **deps**: Update python to >=3.14.7
  ([`9ce242c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9ce242cbae2754ffc29b2e6082fe3e910a343d70))

### Continuous Integration

- Lockfile maintanance
  ([`126e39c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/126e39c5845e43d36a24d3973ff501598b45d66f))

### Documentation

- Auto-sync documentation infrastructure
  ([`488b155`](https://gitea.alexlebens.dev/alexlebens/docs/commit/488b155521675046e672d22eb1eeabf336de4480))

### Features

- Update deps
  ([`f9f2331`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f9f2331c35019c68cc5acff09dbc677839752813))

## v1.28.0 (2026-08-29)

### Bug Fixes

- Auto-sync application versions from infrastructure
  ([`35415d6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/35415d645560b9a2da7a7c73e6497a6bf125d8fc))

### Chores

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to dd5a8ca
  ([`2dcf236`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2dcf2360083ec6c87fb6bffcd4cbb55a89911b3a))

### Continuous Integration

- Single commit for sync
  ([`543da27`](https://gitea.alexlebens.dev/alexlebens/docs/commit/543da2738bc86f422083b85358f7d01e202e4485))

### Documentation

- Auto-sync infrastructure schedules
  ([`c1df16b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c1df16b3f43ae7118548f0177a915a7b586020d3))

### Features

- Updat jellyfin
  ([`733dbee`](https://gitea.alexlebens.dev/alexlebens/docs/commit/733dbeed894042408f420d7ad4e2d18398e3ae8b))

- Update argocd
  ([`c3bc5ec`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c3bc5eca4941a89201a6a2c9d64e573530a2b219))

- Update audiobookshelf
  ([`2fb06e9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2fb06e9d19eeb345de306cb5b6af494b2c8914cb))

- Update bazarr
  ([`760c5f7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/760c5f755b75096e4f996231ac9e3775019d5f09))

- Update blocky
  ([`2872cf5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2872cf59a8b99cf3dd0e270e9a5afbdff796721c))

- Update blog
  ([`555f874`](https://gitea.alexlebens.dev/alexlebens/docs/commit/555f874137d0bf0ccee0cbda0412ddcb3d87f3cf))

- Update cert-manager
  ([`1b66d0b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1b66d0bb1a577bf9555977323c890b9d92e20f26))

- Update cilium
  ([`a9720f7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a9720f7c6d5e0cb2b598c257dd05a83379afba5a))

- Update cloudflare-ddns
  ([`f91e24e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f91e24e51462c6653fc6cead219a89dfb2984174))

- Update cnpg
  ([`8423b93`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8423b9332733532d29fbe42bb1ea964614f2c0ba))

- Update dawarich
  ([`14bbef6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/14bbef607103010e4dd11f08147a2fca62f04a6a))

- Update demo csi
  ([`0e01422`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0e0142297170dcf80b9ea437b06cd172f7b66362))

- Update docs
  ([`d31583c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d31583c913c2156dccd2d85b872e5a4b7e6097d4))

- Update element web
  ([`03774d4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/03774d4af1e7576ca32e777812ddd765afa1ca8a))

- Update external-dns
  ([`a60e7c4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a60e7c4554aaa926f6d551de1a4adcd648486c6d))

- Update frigate
  ([`fce82e1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/fce82e15fcc6b4ec278d5dcde32691c1714eafa9))

- Update garage-operator
  ([`7ebf487`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7ebf4879f10f0e0e309825c918864ec563cfbca9))

- Update gitea
  ([`02961aa`](https://gitea.alexlebens.dev/alexlebens/docs/commit/02961aa714de5cd5b24f3d201d28b848a568b399))

- Update grafana
  ([`bd3be75`](https://gitea.alexlebens.dev/alexlebens/docs/commit/bd3be75fb03825745178e9adcdd1b6a89f78bb9e))

- Update grafana
  ([`49b00af`](https://gitea.alexlebens.dev/alexlebens/docs/commit/49b00af954958caef22bfe380f3058cd0eab0122))

- Update grimmory
  ([`0325eb5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0325eb52aeeae46e4ba158449220ed27ae561fbc))

- Update harbor
  ([`c857598`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c8575980150688da30cce1161f402baa9c897ccb))

- Update headlamp
  ([`f4fedc0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f4fedc0ef176fd66e79e73d3da24d76c9427e6ce))

- Update immich
  ([`7f3d8dc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7f3d8dcf6e809e6f3c78b5f90bd7ed840af25d69))

- Update index
  ([`d5f562a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d5f562a20d0a57694466b813ea5d06daa0dc749d))

- Update karakeep
  ([`3d1c077`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3d1c0771e39e1d3665cd9a2a3253fc442c26902a))

- Update komodo
  ([`830bed0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/830bed097fb60c14e391516d84745692eb735024))

- Update local
  ([`a99da8c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a99da8cb0d286c19fc880c470deaff576a082132))

- Update lock
  ([`5cd888f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5cd888f450dfb524492787b532f97026f35932aa))

- Update loki
  ([`52c2d92`](https://gitea.alexlebens.dev/alexlebens/docs/commit/52c2d921f48758ab8aac7417963f3b70071324fe))

- Update matrix
  ([`1156eed`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1156eedfdb5c846f158121d1b35f336666c2f449))

- Update medialyze
  ([`c1b5304`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c1b5304339ca33b18527c0958e88a825f7d29ab3))

- Update navidrome
  ([`060195e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/060195eebb078879af27b717ed1cfb3f79f145a7))

- Update ntfy
  ([`ecd5049`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ecd50496b22f69762966937a4df8bf1f839732f4))

- Update ollama
  ([`67718d3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/67718d3a90c7d92e1b171ab03e905b9ca58a6467))

- Update openbao
  ([`c17b566`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c17b5669765aa576b226445a03073595e62a5e83))

- Update outline
  ([`cf11caf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/cf11caf343edaab86b60b69366ce19032fb5c38a))

- Update paperless
  ([`4bc9c66`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4bc9c661a1c9eaa496c974b6f51085f3141e4577))

- Update pocket-id
  ([`f48020d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f48020d58085485d2e0e28f182f4da53d5490956))

- Update prometheus
  ([`30b6428`](https://gitea.alexlebens.dev/alexlebens/docs/commit/30b64288369c909adcb5a7494f24166869a67bfc))

- Update qbitorrent
  ([`62b61a0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/62b61a0d51d5b1141d1d374c6f4b90287c62e5fb))

- Update radarr
  ([`ba18b17`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ba18b1717e9665577465941efafdb7ca896bd29f))

- Update reactive resume
  ([`ebe2c2f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ebe2c2f46c172daa743f0369d41b04a6237adfa6))

- Update reference
  ([`8f7a85e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8f7a85e93c07b3d8b2bb931826fc378c47c60c80))

- Update rook-ceph
  ([`115de1a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/115de1a436a58075c699779993ec21376a2b1f55))

- Update rybitt
  ([`f3bfcbf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f3bfcbf90f36755c1b97f8c0fdf3b286cb7703e2))

- Update s3
  ([`60e5128`](https://gitea.alexlebens.dev/alexlebens/docs/commit/60e512838ffa0b217238f4498d89629d93c19575))

- Update secret store
  ([`26d1bbf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/26d1bbfca82836f0c92b87b5441e2c722860c5a0))

- Update seerr
  ([`6c0c693`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6c0c693979c3ebd877191acef7b0b52b0a77e23b))

- Update shelly
  ([`4a02db8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4a02db8095165923ad88660245b2deccbbdda89e))

- Update sonarr
  ([`20ce7e2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/20ce7e2a15cbfa4b935b3023f871d04512ed2d8c))

- Update sparkyfitness
  ([`fd4c4fe`](https://gitea.alexlebens.dev/alexlebens/docs/commit/fd4c4fef2a07aeadf1c6b6c8b196f1ad65732ae3))

- Update tailscale
  ([`901db6f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/901db6fa80b5ab17865a4ae30f7f711e2217592d))

- Update tdarr
  ([`350cda9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/350cda9fe4319456f487112657257c5d22ad6092))

- Update traefik
  ([`a4a482a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a4a482a172b1139eb195829da85d4911c072116d))

- Update trek
  ([`043e48f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/043e48fb5170c2efbd33934aa5b430dd1bb2d576))

- Update unpoller
  ([`3a75c20`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3a75c20bce418a487554d4a892c119089cf21f06))

- Update vaultwarden
  ([`ec714b0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ec714b0e158bbfde2e47a40acc32ae352f814554))

- Update version checker
  ([`51923a5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/51923a5a6e586119e79c96c2f4c9171faeb1be5f))

- Update volsync
  ([`daedf83`](https://gitea.alexlebens.dev/alexlebens/docs/commit/daedf8369c9266afdb1101c391c2137806fbc258))

- Update web-assets
  ([`7cf54a0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7cf54a05b3c13a500c7d2ac55a1282d430fb35d4))

- Update who-db
  ([`6015c29`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6015c29741d97b47d57206e62480346c073b4d67))

- Update yamtrack
  ([`9e1506e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9e1506ea790e29eee61a7f71cb4d1f6743238bd0))

- Update yamtrack
  ([`8d55d55`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8d55d5512f66f8537fec9754cd0a43995f8201fd))

- Update yubal
  ([`9871c2d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9871c2df30f284a56ff4b865f7703a03a7769efd))

## v1.27.0 (2026-08-29)

### Bug Fixes

- Auto-sync application versions from infrastructure
  ([`794a6da`](https://gitea.alexlebens.dev/alexlebens/docs/commit/794a6da0a4c22ae4cb4697fdff495f9ee467d4d3))

- Auto-sync application versions from infrastructure
  ([`eb4acbc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/eb4acbc438daa080b51f62bbbeb7f0f09d620dfd))

### Chores

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 0049d7f
  ([`20b27db`](https://gitea.alexlebens.dev/alexlebens/docs/commit/20b27dbb62f3e69e8b258ccb435a91aa3c1bf5a2))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 72bc126
  ([`9509dd4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9509dd429ed494a74f6634221c39243d764c6afa))

### Continuous Integration

- Add emoji
  ([`fa9210f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/fa9210fdba8fdbe87c9c1cd76110f6bc6e6b6a63))

- Merge sync workflow
  ([`e97ccab`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e97ccab155593151bc734dd022e654eb63f0d368))

- Setup for python version
  ([`2f85cd1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2f85cd1c2ff68cc803cf558ff93a8ec1cb597723))

- Setup from pyproject
  ([`1b32a4b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1b32a4bf7be6d556fb6ae5076848d53bd55f1f40))

### Documentation

- Auto-sync infrastructure schedules
  ([`3788bb9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3788bb92b35ca6724896c6402ab1dcc4e7409a95))

- Auto-sync infrastructure schedules
  ([`2042ba9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2042ba9768d2a663bf98df4a006ce02c5f72f96b))

- Auto-sync infrastructure schedules
  ([`026ee21`](https://gitea.alexlebens.dev/alexlebens/docs/commit/026ee21a0eee79e5973dee8bebe49efd474de3bf))

- Auto-sync infrastructure schedules
  ([`41c5002`](https://gitea.alexlebens.dev/alexlebens/docs/commit/41c50029a42261fab80582012cc8d35363102016))

### Features

- Add emoji
  ([`6b15bd0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6b15bd058d3dbea2bf8687ff89cf8006b18a7f7b))

- Add separate commits
  ([`4cffe48`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4cffe4844460946fa1a99b7a7f2b523eb648ff09))

- Change color theme to blue
  ([`c48d4a5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c48d4a57b659eb3a67e2873d085c320665980d0a))

- Update formatting on schedules to use tabs
  ([`946c868`](https://gitea.alexlebens.dev/alexlebens/docs/commit/946c868a39580c4c93c5926815739eb48204b8ad))

- Update images
  ([`b61d3ab`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b61d3abe9a2f59726c9a6091c20dceb4bbd9ccf4))

- Update shadows
  ([`dcff0e6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/dcff0e66b216d66eaaf1d2101e10d56d99198119))

- Use python 3.12 for guarddog
  ([`f535af2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f535af24c41efc579468a25ca31668f5d6eadfd7))

## v1.26.0 (2026-08-28)

### Bug Fixes

- Auto-sync application versions from infrastructure
  ([`c6a9c19`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c6a9c1956f37271be887a82f354e86f8116eee9a))

### Chores

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 330148e
  ([`f69e0d4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f69e0d4dc7a52a82de7161279e495862d6ed05a2))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 3b64619
  ([`7216716`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7216716a20783c26b0b6bde3b3ca5939b5ee81a4))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 5ab76d9
  ([`61d51eb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/61d51eb80f83d36d76805fe93fe31a0803e0298b))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 668ba57
  ([`6c2e9ab`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6c2e9ab41c0cb67d0b75cebe2f598f040fd383e7))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 774c622
  ([`ca90d03`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ca90d03cadfe3332f822b350e8a26fc68102ce74))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 8433693
  ([`c707af7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c707af78dd8e927260c8c1f5f5217e50792f28de))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 8500188
  ([`f86480d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f86480de8353ea0aa33dee9984e0d1b1b7b2d8a6))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to cea67b5
  ([`14e6d02`](https://gitea.alexlebens.dev/alexlebens/docs/commit/14e6d02b90a7d09771aaaee59129808f892a4862))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to db2bf4c
  ([`10f6646`](https://gitea.alexlebens.dev/alexlebens/docs/commit/10f6646492f532b64e6a9cea1147fcc95b20d022))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to f7d104f
  ([`f770292`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f770292a9b3ca0e63a452a442a1a3a3e2a660ac7))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to faf9ecf
  ([`547605f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/547605f09f2dceff8b8297d30ff924dbed127c2b))

### Continuous Integration

- Change varaibles
  ([`bda51ee`](https://gitea.alexlebens.dev/alexlebens/docs/commit/bda51eecabde44f688f4f5802b633255a7dd3636))

- Remove login to docker hub
  ([`a13e06a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a13e06a7d6eac2599f880e2af26f3139765ccb1c))

### Documentation

- Auto-sync information from infrastructure
  ([`aef2be2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/aef2be29dafd2b81b470f9519cdc422ef209587b))

- Auto-sync information from infrastructure
  ([`eea4d43`](https://gitea.alexlebens.dev/alexlebens/docs/commit/eea4d437ca31307b31cde63efc5a5c7b43a9c118))

- Auto-sync information from infrastructure
  ([`513f6d1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/513f6d115aa535d9f4494a28518ed6d170e56429))

- Auto-sync infrastructure schedules
  ([`0d75384`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0d75384c47f565216e8ba66ac34b6a50295f2c33))

- Auto-sync infrastructure schedules
  ([`31f4339`](https://gitea.alexlebens.dev/alexlebens/docs/commit/31f433933eef37200b1b9cbe44e54735d320f169))

- Auto-sync infrastructure schedules
  ([`e543e02`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e543e021984f3029f079958e8a83e0a6d7eb72c9))

- Auto-sync infrastructure schedules
  ([`b89fa9d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b89fa9d7f98429855d323856a94ee295be60a8e9))

### Features

- Change domain
  ([`1a92ecb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1a92ecbb962e75fd1d9947c0ec2f96d93e8c9725))

## v1.25.0 (2026-08-26)

### Bug Fixes

- Auto-sync application versions from infrastructure
  ([`78ddc53`](https://gitea.alexlebens.dev/alexlebens/docs/commit/78ddc53bb127e7b1dbe7175d1cc8c34f92e32e59))

- Pin python
  ([`cfe2e13`](https://gitea.alexlebens.dev/alexlebens/docs/commit/cfe2e13186fa275f75dfe83088f168f78ef9d0fb))

### Chores

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.57
  ([`00751cf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/00751cf484ac0be0114eada5d232881d64b9c8a5))

- **deps**: Update docker/setup-buildx-action action to v4.3.0
  ([`f03d5b8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f03d5b89671a4e654a0d6616a945e945ec724236))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 00699de
  ([`790fc97`](https://gitea.alexlebens.dev/alexlebens/docs/commit/790fc973bf7e40eb8a269f548c3cff9577c2e575))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 0a93296
  ([`bcc7607`](https://gitea.alexlebens.dev/alexlebens/docs/commit/bcc7607facb612d12bd13f865294f34e7722a605))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 23183a4
  ([`c9bd8fa`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c9bd8fae5bd36c3b7c9b46cb6b015e18b6efb40a))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 27f008c
  ([`bbe7280`](https://gitea.alexlebens.dev/alexlebens/docs/commit/bbe7280e4a6b97015c4d3174d1ebe75796fa1e04))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 3a189fb
  ([`7fae58d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7fae58dbab7ae1fa0e678cab7928d86f68cc498e))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 4823735
  ([`0005e18`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0005e1846b1e556475ae4c4a82d5cb22f7a8af74))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 59556c9
  ([`1252d3e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1252d3e148d23c4c8a36ea598e4521d249fa7cf6))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 5a99371
  ([`3a48d6d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3a48d6d8f1cd57cec0b73491bee4dc12b580d17f))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 8903138
  ([`ff746a1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ff746a1133c91fa58e8e41de756d67d31b623219))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 9596046
  ([`8e2840a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8e2840aa1708fa037395a1a457c2a9fabfe8d933))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 970eaea
  ([`e5b0406`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e5b04069ed20062f99823bb7d9c4d958459202f8))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 98c8add
  ([`d7e7d2d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d7e7d2dcdfe6fb101c9ee4447ca0e300a3cfec31))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to aa788da
  ([`06904f3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/06904f323a735e4dc11f63bdde23c4741e1e7eac))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to cb7aa82
  ([`158ea4a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/158ea4ab74df8ea60050652e79ddeed57c5c6d2b))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to e49d149
  ([`85bd13b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/85bd13b0455c8bf4fdd2d3717e860e9dbc2bd731))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to e6b93e7
  ([`1935c07`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1935c0789250f884ab7dd2890dd87a016ffb2773))

### Continuous Integration

- Change varaibles
  ([`33e804a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/33e804a2464d4311133600d3ab318b6673af3b05))

### Documentation

- Auto-sync information from infrastructure
  ([`a73b321`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a73b3214503d7c81c2cbc44480f0dfc8e0d3776f))

- Auto-sync information from infrastructure
  ([`4ddbae2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4ddbae25c9b687d3e8aef8c844f07df46e295bd8))

- Auto-sync information from infrastructure
  ([`e9e7bb7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e9e7bb771d32a2df105dc0160f65686098d96fdb))

- Auto-sync information from infrastructure
  ([`a529d13`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a529d135eef423ffde6ee2a4ca21f28dcb0827c8))

- Auto-sync information from infrastructure
  ([`a0e713e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a0e713e8f87bd9d876a3bd48e67d105e93d9fc66))

- Auto-sync information from infrastructure
  ([`b8f8a8b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b8f8a8b109da628f980aa789b23bc86526a7f570))

- Auto-sync information from infrastructure
  ([`4b48a16`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4b48a16135a14a7ded161ee45ec76ac6d181d7f3))

- Auto-sync infrastructure schedules
  ([`238471b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/238471b1efc7327c145790270157677f813e415a))

- Auto-sync infrastructure schedules
  ([`b77872e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b77872ea44c249f2a9547396b38658100fb7194a))

- Auto-sync infrastructure schedules
  ([`595ec10`](https://gitea.alexlebens.dev/alexlebens/docs/commit/595ec10c8fcbf3824cd0f02ffcceeed4e075ed1c))

- Auto-sync infrastructure schedules
  ([`5b14eb5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5b14eb55480264add34bc854b6cbb7479e40ea20))

- Auto-sync infrastructure schedules
  ([`0ad07f8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0ad07f8515b908d578984c2ad99f4f54f2cecf11))

- Auto-sync infrastructure schedules
  ([`073fbcc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/073fbccbf0563c95eb8c45d6e59400201f68bdcb))

- Auto-sync infrastructure schedules
  ([`f5662c7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f5662c73660771a2bb5607fb90a864b6cc36b1ed))

- Auto-sync infrastructure schedules
  ([`3c2f039`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3c2f039200fc8b8644617ea11354af891bc288d8))

- Auto-sync infrastructure schedules
  ([`313f75b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/313f75babdc74ff1666952d6df3596a13984cfa9))

- Auto-sync infrastructure schedules
  ([`0b958c2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0b958c274cd2e700ec875b9530718a0939e0622b))

### Features

- Use dev for gitea
  ([`28719af`](https://gitea.alexlebens.dev/alexlebens/docs/commit/28719af13985195f6bdb1218b465eaeda4f77494))

## v1.24.0 (2026-08-18)

### Bug Fixes

- Auto-sync application versions from infrastructure
  ([`a69cb45`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a69cb4521250ed9057f96bd14276856972b4ddca))

### Chores

- **deps**: Update astral-sh/setup-uv action to v10
  ([`8c78882`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8c788821e39d3b3a11366ac83339473c47dc07f5))

- **deps**: Update astral-sh/setup-uv action to v10.0.1
  ([`c2d6759`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c2d675989e691c3f1d12efcd715c7e122c677a5a))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.54
  ([`a6e05da`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a6e05da9423dfa9bfb93953dfcbde6d5160d8bf1))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.56
  ([`2c5851b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2c5851b4c0daf7fb279957292466f374a11e53be))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 01b5fdd
  ([`cd775d2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/cd775d2f98441126e79b21af22778669ff2aaa19))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 03dec87
  ([`dfe6efd`](https://gitea.alexlebens.dev/alexlebens/docs/commit/dfe6efd945f5a00cb5dad363d208a665a723a4c0))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 0772140
  ([`a90b66a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a90b66a405df93f1cf6d368cb772939cb7d193cd))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 0e7515e
  ([`be9b775`](https://gitea.alexlebens.dev/alexlebens/docs/commit/be9b775b8dbcece96ebe465145b71b1dd48d3f82))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 11819ff
  ([`b6be229`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b6be2291552b6a34247701d02f3b195d345c04a5))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 160ebb4
  ([`208e439`](https://gitea.alexlebens.dev/alexlebens/docs/commit/208e439cddaa9078188f9ca311c8c3d214157a45))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 36e4288
  ([`49c361c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/49c361c90c11ef6989bc53335e5e3ab363090344))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 3b9a9f8
  ([`3999a3a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3999a3a923d057ec42047183c0d9fe782836d39a))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 51194bb
  ([`809015f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/809015f0322c46d0012d8846cc6a9cb28dea3607))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 6a7cf82
  ([`d36911c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d36911ca3b2bb2868ffa418dd2d7a1771b7eaace))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 818f93d
  ([`9dfd839`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9dfd8396f7c08fcbf525e03bc4e87c0aeac6c0ec))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 90759c9
  ([`b3d37d0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b3d37d08bbbc422210a5a4ac243a4bd2af1b21a3))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 95e78eb
  ([`d0f1fcb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d0f1fcb40fadc6b0e549632a7e61ecbf58ba429b))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to a0c0b82
  ([`7d66d5a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7d66d5af36d50ad3a5739436dd6542b0d4a2254d))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to acb3994
  ([`c64c4e6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c64c4e62b4ea00db49f20e8527d5b23787fbd219))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to b35bb89
  ([`d76eaeb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d76eaeb0a4184eef495c65bebc1eb47c4ff19811))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to bb8dbd8
  ([`d9fa77b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d9fa77bea92ce54a9765deabfd9963034ac6b8ad))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to c306f0d
  ([`e7fd290`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e7fd29098bc5426f47fce55043fd15e2dab3f90e))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to d0c00f5
  ([`9f65758`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9f65758d375fab0d1d2ff58bbfe0924fcb8b1f52))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to d3d60a8
  ([`800e188`](https://gitea.alexlebens.dev/alexlebens/docs/commit/800e1883f286599ffb776ca8eef50a73e188ca47))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to d7b833d
  ([`8842a9a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8842a9a217c6e61c9e27137473781c30839fb8db))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to dba8b30
  ([`b1f834e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b1f834e8231aaf50954ce39a3cef4a3e940971d0))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to e28fae2
  ([`ddb14d7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ddb14d7c7860ce289413bfce2a1a5eabd4d2aef3))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to eca4654
  ([`081c48a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/081c48ad27b2d345026459a9dd0c055dd518f50c))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to ed29b98
  ([`45ce5f9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/45ce5f915ee81cf506cdf2ba271591090fa14bb3))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to f2ecbe8
  ([`c0f8efa`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c0f8efa2becf7415044f151d418ac7de8a0424e8))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to fe47c58
  ([`5522f4c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5522f4c0708a2e620759c2b1972ec07dd2df7f94))

### Documentation

- Auto-sync information from infrastructure
  ([`4522c36`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4522c365520f6111127405ea94bcdeb24639d175))

- Auto-sync information from infrastructure
  ([`d8e703e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d8e703e7a39c1cab66d0ce2e97a41f9e7ba272a4))

- Auto-sync information from infrastructure
  ([`1de1353`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1de1353dd417d39e3a0469245f09ff1f558f5caf))

- Auto-sync information from infrastructure
  ([`430c433`](https://gitea.alexlebens.dev/alexlebens/docs/commit/430c4335c2334347a57d064a9d1c009026a6a6a7))

- Auto-sync information from infrastructure
  ([`b42f660`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b42f66088e83a66215d1c78ce305ab9be159edd7))

- Auto-sync information from infrastructure
  ([`ef1f40c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ef1f40cf0e369bfa50f87c19e356c08eb8e32ceb))

- Auto-sync information from infrastructure
  ([`2e09f72`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2e09f720ef896a7f0e1277d8d2a8c1b28d7c03d5))

- Auto-sync information from infrastructure
  ([`e18d48e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e18d48e8038e39f1b3448dc082916dea71d0e12c))

- Auto-sync information from infrastructure
  ([`e6b76b5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e6b76b51d3537a49678b23fe4997fc25103052c6))

- Auto-sync information from infrastructure
  ([`eb59292`](https://gitea.alexlebens.dev/alexlebens/docs/commit/eb59292da49ee9cd7a587638e7b92c2eaf81058c))

- Auto-sync infrastructure schedules
  ([`14ad725`](https://gitea.alexlebens.dev/alexlebens/docs/commit/14ad72578c83b6a99d4ebd4b09cb645bd35f4ee5))

- Auto-sync infrastructure schedules
  ([`f2dfef3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f2dfef3d22b6d4181694e615260b642c689b3910))

- Auto-sync infrastructure schedules
  ([`658d4c3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/658d4c33be842b4cf5af581e62d54f72e094afe6))

- Auto-sync infrastructure schedules
  ([`2a8b801`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2a8b801409d387fe79d87d696ba5e3d2371c99c9))

- Auto-sync infrastructure schedules
  ([`35ec0a1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/35ec0a17430f926c03e2ee2a1b0cea614dfe3728))

- Auto-sync infrastructure schedules
  ([`11cb9ed`](https://gitea.alexlebens.dev/alexlebens/docs/commit/11cb9ed050725277815680242c14097c07a01ace))

- Auto-sync infrastructure schedules
  ([`3e6f5f7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3e6f5f7f04690b986fa701f28a7db7b9e54b587b))

- Auto-sync infrastructure schedules
  ([`a8ac89f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a8ac89fb48daf29f875c923fd329e12933b1e2bd))

- Auto-sync infrastructure schedules
  ([`5b265c8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5b265c88616fdeb5cea41bc6612de7d313582312))

- Auto-sync infrastructure schedules
  ([`aab37e3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/aab37e3df1ee80cc070532667a3b7163b70176a0))

- Auto-sync infrastructure schedules
  ([`60477fe`](https://gitea.alexlebens.dev/alexlebens/docs/commit/60477fee9ff80dc28c395056b6a6298b8d6f4039))

### Features

- Add doc for route on rpi
  ([`183dff7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/183dff734e761e2ad7cbe40b1aafc9a655ad73ec))

- Remove link to rclone
  ([`d609413`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d609413d28957a3484aaff4051e50aa6eb7d78a4))

- Update logos
  ([`4a834fb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4a834fb3f8fb8aca16924d68363f69233a244767))

## v1.23.0 (2026-08-09)

### Chores

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 039dbb0
  ([`be4eedb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/be4eedb9780b79ad5248064c2fae5d3d6d945ff5))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 0db068e
  ([`40667d9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/40667d9e769178d5a10767af48f40aedda475c9d))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 1601258
  ([`c5858b0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c5858b040e38bfa5689851ec2041ebff9d1d5a34))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 26a4ced
  ([`3a9eca0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3a9eca06500408a230d910f7482110e9addb703e))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 2d8ba2f
  ([`82eb10b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/82eb10b65b682256ac80276b5341727c73a9ec9e))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 3e41491
  ([`236a4f6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/236a4f6495c2cdd158e3167f2a02aafbf6839b58))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 63569e5
  ([`9582716`](https://gitea.alexlebens.dev/alexlebens/docs/commit/95827163ee608243cbd62ea0101da455f8d708fa))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 64775eb
  ([`1d4959f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1d4959f323381f607c1e85f9b30a734c92b177c8))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 64e54db
  ([`aa40b60`](https://gitea.alexlebens.dev/alexlebens/docs/commit/aa40b6098ae0a37ccb4c2e64e1f463884ee146d9))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to a34836f
  ([`ebd0957`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ebd0957a6c4a48eb4e62a5abdecaa243f47c4e80))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to b6bcb74
  ([`5901d41`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5901d41cb15d1d11389788a33a4386b8ee3f178e))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to b9e2002
  ([`9de1e29`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9de1e29a9c67cab579476ffb0a16d1687b22b36c))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to bc72b76
  ([`c007b26`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c007b26a9c56296e4f440ed8dbf865eaf9f17a24))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to e75e588
  ([`66f115f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/66f115f4e4ee832016cb584d3f456407722baa6e))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to ee82485
  ([`faa9ffe`](https://gitea.alexlebens.dev/alexlebens/docs/commit/faa9ffe5e78c399299628ffc384f381e6f925bec))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to f2b16c2
  ([`11f4beb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/11f4bebdc60d433666b76a7a7dd8bd54bb43a3b4))

### Documentation

- Auto-sync information from infrastructure
  ([`33a5b71`](https://gitea.alexlebens.dev/alexlebens/docs/commit/33a5b71eec75870f8acd3c19f6eeb2058bb2f2dc))

- Auto-sync information from infrastructure
  ([`b9c0be8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b9c0be88ca7dbb6ba7d9f8b13a0310f0c2003891))

- Auto-sync information from infrastructure
  ([`cdf5afc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/cdf5afcb30880df376649c002988d56f364ca5a3))

- Auto-sync information from infrastructure
  ([`c4b6f43`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c4b6f43524ef5730978e63a20bccdc18efd9b67f))

- Auto-sync information from infrastructure
  ([`e262ac7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e262ac7f7d47d18e189e9fac7f5edc388cf195e4))

- Auto-sync information from infrastructure
  ([`28ab924`](https://gitea.alexlebens.dev/alexlebens/docs/commit/28ab92433c25d14190e736f2ea8c6a8bc651bd05))

- Auto-sync information from infrastructure
  ([`282b40c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/282b40c39dceae8e849b654a6c4dc56d768ba4dc))

- Auto-sync infrastructure schedules
  ([`8ff545e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8ff545e143fe13972baaece94b1140186fdb2bdf))

- Auto-sync infrastructure schedules
  ([`ce18e11`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ce18e114a03034ff2d2caf7e4c0d140f07659a26))

- Auto-sync infrastructure schedules
  ([`8265eeb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8265eeb78073feaf369312a1a8e47f2dd97ad3e7))

- Auto-sync infrastructure schedules
  ([`d00d21c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d00d21c6a7963bd8e4c4a7026c21b2d6045dee66))

- Auto-sync infrastructure schedules
  ([`0d65a83`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0d65a831b1bc6e84674ac630b841b7a040a707f3))

- Auto-sync infrastructure schedules
  ([`8a9f891`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8a9f8912f26ca4f90f6c498b034469d7b060e5fb))

- Auto-sync infrastructure schedules
  ([`c665b1f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c665b1f2f92556ef7982dfb34b05f4cd37ec06d1))

- Auto-sync infrastructure schedules
  ([`1a24ab7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1a24ab78800c3fcc2db48e66e064aee02cea8106))

### Features

- Update zensical
  ([`72effcc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/72effcc2213b6ceb84110100cf8dbfae57cd5632))

## v1.22.1 (2026-08-03)

### Bug Fixes

- Cache on build image
  ([`d357066`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d3570664c18bfdad244eed140f96beaea069d96e))

### Documentation

- Auto-sync infrastructure schedules
  ([`b6f0d52`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b6f0d526efe7c8b2e6ba94f895298f9aef68a862))

## v1.22.0 (2026-08-03)

### Bug Fixes

- Auto-sync application versions from infrastructure
  ([`b59b773`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b59b773c24e5b7aec3bf78cfa660d5f87462290d))

- Image alt
  ([`8154855`](https://gitea.alexlebens.dev/alexlebens/docs/commit/81548556908eaf74fe5146006f6f7e1e8669eaf1))

### Chores

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 1400de9
  ([`e25c5db`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e25c5db4b0460557862974306163a6041da071c6))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to d94898f
  ([`d0a5977`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d0a5977195037300150858b0cc6f4af9ab7e71dc))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to e23f94c
  ([`0701631`](https://gitea.alexlebens.dev/alexlebens/docs/commit/07016310f3a62c5e1bdcf09ad6b887f684847351))

### Continuous Integration

- Consolidate scripts
  ([`90d357b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/90d357b1cc7d92acd7a0cec1d6f0b009225686ac))

### Documentation

- Auto-sync infrastructure schedules
  ([`03bf765`](https://gitea.alexlebens.dev/alexlebens/docs/commit/03bf765c4ba6496571c5f37b4514a4f1d466be54))

- Auto-sync infrastructure schedules
  ([`baf89ab`](https://gitea.alexlebens.dev/alexlebens/docs/commit/baf89ababae86b39be1eb4e810dfcbb71e3377de))

- Auto-sync infrastructure schedules
  ([`33883e7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/33883e7423aaa56695a4793e5059bb3592f6f3f9))

### Features

- Add ntfy
  ([`bb9307b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/bb9307bf74c53c790a07352d2491b08c35d93008))

- Add schedule script
  ([`32f91cf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/32f91cf0f4d94262853d78929535945d7557cbd8))

- Build after script
  ([`880a3fd`](https://gitea.alexlebens.dev/alexlebens/docs/commit/880a3fd5d21dc7e7b4e8fb3cf9636d6e94e416ef))

- Cache script
  ([`37afd72`](https://gitea.alexlebens.dev/alexlebens/docs/commit/37afd72b3c2ea58d64618d237823807bcfbb0fc7))

- Css adjustments
  ([`f082dcc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f082dcc216f801d4cbca23a7de9ecbd9a09973d4))

- Prettier format
  ([`a6c12d4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a6c12d4c6c273850e921bfb7e8ea592cfce4c397))

- Remove figure/image from schedule header
  ([`cdf429a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/cdf429aa58ac72c3fc34f2b7a8a4ab9f0c0d5a44))

- Rename script
  ([`a69ea07`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a69ea071dc9dfd04bf518d2d4199ce9e1edaf011))

- Update deps
  ([`2973112`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2973112afeb2b6cf50d7e9ad74c24e338399de10))

- Update formatting and layout
  ([`0abc4a3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0abc4a340db0ebfb2526cd55fdedd679a7a7c66e))

## v1.21.3 (2026-08-02)

### Bug Fixes

- Auto-sync application versions from infrastructure
  ([`af06dcc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/af06dcc2d56cba5dffe163e938de8fa33735569b))

- Auto-sync application versions from infrastructure
  ([`1037805`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1037805357906750e9beab00fd17cd749ba193d8))

- Auto-sync application versions from infrastructure
  ([`c0e876b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c0e876b5a0c6e5a8bf42898b7fa7484ae9b36d94))

- Auto-sync application versions from infrastructure
  ([`64c3d7f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/64c3d7fc3a47700e2a8f1c9d222736d46249f61e))

- Auto-sync application versions from infrastructure
  ([`f55ddf1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f55ddf131538b325e0bbee9a90dc27c644b6ec0d))

- Auto-sync application versions from infrastructure
  ([`38e5738`](https://gitea.alexlebens.dev/alexlebens/docs/commit/38e5738db546f21bfd6399e2e641053728a61971))

### Chores

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.52
  ([`ba81561`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ba81561615eac54e7626f2248d07fa3cfd3ab0fe))

- **deps**: Update docker/login-action action to v4.5.2
  ([`6123c5b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6123c5bd08a7d976269e7224a87c01cc62ca1d39))

- **deps**: Update docker/login-action action to v4.6.0
  ([`78e882f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/78e882fc6ea558cda0ff1f30d69a57bae1f98191))

- **deps**: Update ghcr.io/renovatebot/renovate docker tag to v44
  ([`1cdd1ec`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1cdd1ecef5d7fa8a5c0fc0f8290aaa7750f6dc97))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 0a42080
  ([`1c0fa92`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1c0fa920100c88f73d98f54ade54a86ac2da9808))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 2a4e6df
  ([`5bf1397`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5bf13974ed802c012ea17e3223188df57025f3b2))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 3b72fc4
  ([`6545d62`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6545d62678b41aa2a09dd9158a62b7191f676660))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 5530da1
  ([`61bd032`](https://gitea.alexlebens.dev/alexlebens/docs/commit/61bd0320f6deb25cd72f1399737a583f40b9e77a))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to a1059bb
  ([`e29cd6a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e29cd6a141e4ee869f1817d4711a3114ec7edb49))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to bd7d8f6
  ([`ad56bec`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ad56bec29137cf1aa4f09049dee3fe7a3555b611))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to bf0df5f
  ([`f816439`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f816439005ca4a354280a638b33e37413ebdabef))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to da02044
  ([`4cf2eef`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4cf2eefcdb96ce13a90e4dc35585e0015d33e3c4))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to de04d27
  ([`c557c62`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c557c623b41e916729c18541b874903d00b7760e))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to e22ae7e
  ([`e417e3a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e417e3a8c225a8feca65567107870a2aa000d524))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to f77664c
  ([`9b4c50b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9b4c50bf6b98f2f962b5142ae59a908b877431e7))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 0de2072
  ([`243ca2d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/243ca2d0a3ea1aeb0efad9e1309558e0babc7306))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 2606730
  ([`ce36d2f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ce36d2f7e4f32b062e3af325d0ec3403ffe47ddf))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 3813f70
  ([`f261c9d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f261c9d4559de28d83b136da6051fc3d1b55732d))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 43ab815
  ([`c0caab7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c0caab741dce5b1f53c63e6791484f9b87957af8))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 7768d63
  ([`d75ba66`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d75ba667dea96e2a484eed699e4f75ed1ce35cae))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to 82c8dbd
  ([`2207c3d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2207c3d4902f33e30e9e05c40cc25969212c6c4c))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to b7c15ab
  ([`fbe3389`](https://gitea.alexlebens.dev/alexlebens/docs/commit/fbe3389a018d452d7bf5140837802e9ad07c0dc4))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to e0b6217
  ([`25c27d6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/25c27d610daa6a43c6e61f41337e0f52e80f573d))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to e8c7ccc
  ([`7ffc5e3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7ffc5e3d7c23b48586d2d36abcf11c94966022a4))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to f4deb31
  ([`d7c78d4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d7c78d4052298000c07ebc7410cd984966759c1f))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to f977cc1
  ([`79c63f6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/79c63f6ffbd4214b6899e83e73ffb28cd6074224))

- **deps**: Update ghcr.io/renovatebot/renovate:44 docker digest to fd17401
  ([`5e280be`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5e280be40a463b6f85b65005059cebea5bf78aca))

## v1.21.2 (2026-07-26)

### Bug Fixes

- Auto-sync application versions from infrastructure
  ([`6e7a106`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6e7a10686f5b6fe0ecaf452094bf75025672d548))

- Auto-sync application versions from infrastructure
  ([`9cd29b7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9cd29b7fcf3a1fd389938cd49e31d25dc89e4984))

- Auto-sync application versions from infrastructure
  ([`07d9996`](https://gitea.alexlebens.dev/alexlebens/docs/commit/07d9996b78bae1c568c4a76a2f6734538965ca42))

- Auto-sync application versions from infrastructure
  ([`b2da779`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b2da77908de53083b431dec777dc45e327c000bb))

- Auto-sync application versions from infrastructure
  ([`398c81e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/398c81edddbcc2054c220534df44ac196e361301))

### Chores

- **deps**: Update actions/checkout action to v7.0.1
  ([`0b59012`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0b590124774fef79df59d5d4af4cc812c34f6233))

- **deps**: Update actions/checkout digest to 3d3c42e
  ([`e797a03`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e797a03e496dccef22fe9192094d17558ecb1cfe))

- **deps**: Update astral-sh/setup-uv action to v9
  ([`4ff6490`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4ff64909d10a72e610409b2b9da9a4640f6add03))

- **deps**: Update docker/login-action action to v4.5.0
  ([`1509ffa`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1509ffa3ea1505395c4113bebe8a92d40a76ea39))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 04d242d
  ([`3bd9dea`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3bd9dea864e8ae5549ddbdca44522d41669bfdad))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 0837222
  ([`515475b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/515475baeea7fbfc5f7e59248e30b90c52fb0856))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 12ff9cc
  ([`ea444e4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ea444e4dcbff8fe4d80aed6b36bcbe6282489cb1))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 2058361
  ([`93d1a3f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/93d1a3f2ad98f0b35aca711496b8b6c0bcbc8afe))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 5485fdd
  ([`6ebcd47`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6ebcd47475fc8c4d98be68660b246ee00752a6a3))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 6aaa848
  ([`43618ba`](https://gitea.alexlebens.dev/alexlebens/docs/commit/43618ba1865bb142a3971a8b6b50289fdbfcc2c4))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 7737688
  ([`24dfccf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/24dfccfba419c4490d34f28b99d8f3cf4880e65d))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 8aa63d0
  ([`d578afe`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d578afebafe92c3f2e81e9a0e1d31c600fd159ae))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 90153a8
  ([`d004408`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d0044085cf1d27ca6b1dcb88e7d5424bae1e87ec))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 9117019
  ([`3d0e7fd`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3d0e7fd8619a898e4ef7b291891663e0e8863a07))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 94d7c73
  ([`782395c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/782395cd6d967bae0b5a1dbeb7319b14968058ee))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 9be9e42
  ([`35b3294`](https://gitea.alexlebens.dev/alexlebens/docs/commit/35b32948b2f67651c95045f3886744b70031d3c8))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to b2c3ab8
  ([`2f4c924`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2f4c924582f18dab30c5610f1fd481b1232c18cd))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to b640a73
  ([`49ac93e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/49ac93ecdcbb5f4a5061352fa2a35af6f9c47de7))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to b908d84
  ([`3ec9255`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3ec92550e1ce55cb8d2cce4d8813ffe3336e6042))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to bdfacab
  ([`2697cca`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2697ccadc352011e44c031038d5c0b769f4c14d1))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to cbdee70
  ([`e231a24`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e231a241a0d3b06a401ad8053303b9b1345abffd))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to f0902eb
  ([`5886472`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5886472af9d5697fdfb9ef9be5ec42d4463e6647))

## v1.21.1 (2026-07-20)

### Bug Fixes

- Auto-sync application versions from infrastructure
  ([`9d51b93`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9d51b934dfde202608333d0c87b2975eab3967dc))

## v1.21.0 (2026-07-20)

### Bug Fixes

- Auto-sync application versions from infrastructure
  ([`389fb23`](https://gitea.alexlebens.dev/alexlebens/docs/commit/389fb238a9da35121c19937e14e0239667982fb5))

### Features

- Update trek
  ([`a400e5e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a400e5e6ec462dd1d1ed5867352d90ad0d31e1be))

## v1.20.4 (2026-07-20)

### Bug Fixes

- Auto-sync application versions from infrastructure
  ([`501de42`](https://gitea.alexlebens.dev/alexlebens/docs/commit/501de429cc79ed36d0e190218b2a82a3173d6114))

- Auto-sync application versions from infrastructure
  ([`2571dde`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2571ddeaa481f39ac88b647e050bf360def0c1f3))

- Auto-sync application versions from infrastructure
  ([`0369b20`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0369b206a39fd4a32cbbc7238ac562311e890402))

- Auto-sync application versions from infrastructure
  ([`fdc3087`](https://gitea.alexlebens.dev/alexlebens/docs/commit/fdc308751d35e85186ac66a70b6b611491f3bcc3))

- Auto-sync application versions from infrastructure
  ([`309e396`](https://gitea.alexlebens.dev/alexlebens/docs/commit/309e3960b400ba958b50c2916296601216bfd1da))

- Auto-sync application versions from infrastructure
  ([`8b60a43`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8b60a43b942aa7944d619f9cbefaa4e7b56fc9d4))

- Remove link
  ([`ae54232`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ae54232e757f8a294e60d77b9b76980ae35ce2dc))

### Chores

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.51
  ([`91699c3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/91699c383782a8eda61f8f52f31ce72688d5c8ce))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 042b110
  ([`5018a2a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5018a2af7aefd7d95c652c366b6fa234b655c07f))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 062bec4
  ([`443bbcf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/443bbcfbfd01ffca6d32319a564c5175aedf1eba))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 0ee1b02
  ([`d8d3cd5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d8d3cd51a19c5d1a88e426288f27d9003702fde6))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 142e252
  ([`b8c9f56`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b8c9f56a1fb28e23eefa8b6aa14850d5e09cd581))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 1820f4d
  ([`aa93d68`](https://gitea.alexlebens.dev/alexlebens/docs/commit/aa93d68b772a9514d67863db1d152b195646d8af))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 2d55099
  ([`db8cbc9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/db8cbc954d4ef7d60a486e8b334a76db68e30509))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 3af233e
  ([`c32d9fd`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c32d9fdaa4e257d4466801a845c890c61b8a6580))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 41cdfcc
  ([`aa453f0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/aa453f065a71ef0714b603f67febbbcd17acf6a7))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 6f215fc
  ([`2a9c79a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2a9c79ae48c8360944426cebca57da2cce64f513))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 6f28799
  ([`c9aa285`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c9aa28591e300cc5886c03458d47859d1383d451))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 7d9f8ff
  ([`2df233f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2df233f54ece5846e2ca2436768bcf198416cb3c))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 80b3ee7
  ([`8744925`](https://gitea.alexlebens.dev/alexlebens/docs/commit/874492526161776f08010dad690d76f3f588b530))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 92fc74e
  ([`16bd579`](https://gitea.alexlebens.dev/alexlebens/docs/commit/16bd57941ee3434be6daf0d6a05b6055e6f9b289))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 96abb1a
  ([`d74005c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d74005cb506e09f44f916ab2935f2636ab9bb9cb))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 98ec7a9
  ([`be7f5e1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/be7f5e10b7dd1921cbf60c6c0a05db4b0095d032))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to b45dd18
  ([`b541e4a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b541e4a83c91f9a1813b7985d00d5e8ce283ef80))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to ef296dc
  ([`86019c1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/86019c1aaa6d5f2e2d23299b6db0ec62d4ef9fdf))

## v1.20.3 (2026-07-14)

### Bug Fixes

- Auto-sync application versions from infrastructure
  ([`489b676`](https://gitea.alexlebens.dev/alexlebens/docs/commit/489b67615989b84987b6e1716bc7a0e868e6d2c0))

- Auto-sync application versions from infrastructure
  ([`d875c1d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d875c1df25aa7da125554de0c6805cf2715ac46a))

- Auto-sync application versions from infrastructure
  ([`40da6cd`](https://gitea.alexlebens.dev/alexlebens/docs/commit/40da6cd2b461e0d51a128b5910a78ef772380ba8))

### Chores

- **deps**: Update astral-sh/setup-uv action to v8.3.0
  ([`38624de`](https://gitea.alexlebens.dev/alexlebens/docs/commit/38624dedac53458a659fc3c81734b1ba5aa457c8))

- **deps**: Update astral-sh/setup-uv action to v8.3.1
  ([`47d61d1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/47d61d1552d86cf45c617a7a6734c03a90c0d776))

- **deps**: Update astral-sh/setup-uv action to v8.3.2
  ([`d4ff2f0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d4ff2f0e1a3bd67f1bc13168c884ec8743c3797a))

- **deps**: Update dependency python-semantic-release to v10.6.1
  ([`93d3314`](https://gitea.alexlebens.dev/alexlebens/docs/commit/93d33147e6ac6eaf45267d62bde7e67c9cb45add))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.47
  ([`47b0206`](https://gitea.alexlebens.dev/alexlebens/docs/commit/47b0206ff34e98a9af69dc34c5b13ee36a7344fe))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.50
  ([`605b571`](https://gitea.alexlebens.dev/alexlebens/docs/commit/605b571fe0be0fa0bdf0d185314c06f8577c05b8))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 381a688
  ([`28ad3c6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/28ad3c676a9c4720192b0c0316d9f9ee744fd88c))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 5f7422a
  ([`f1ffeef`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f1ffeef9889b2ca8166dc51c398ab14c2e4a8117))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 6d6fd4d
  ([`d657123`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d657123e98a8265d0d1713abe243cd0dc6ebbc1f))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 8eabe48
  ([`269f6b4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/269f6b4aef65e566338c7824407604342d142b8a))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 9a24d75
  ([`807d668`](https://gitea.alexlebens.dev/alexlebens/docs/commit/807d668e23d0ed5829342b07c66c7f0c9e698c25))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to adc66d8
  ([`4b3a156`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4b3a1561fd8c8f7fcf8cd6264ddd9f893fc050de))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to aec9bb9
  ([`2c3fe10`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2c3fe1044626ad63185f2d34a68d187b75d729c7))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to b4c05f4
  ([`ae82276`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ae822767338b650492957c1f85d737e23fa26241))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to da34f0a
  ([`6b224df`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6b224df83479630ab156bb004856f0af0d41a8ba))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to dbdb501
  ([`1d6e3d5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1d6e3d5ba2e0f62a962d1aab9f4664ecdd0ab4d4))

- **deps**: Update lycheeverse/lychee-action digest to e747777
  ([`e4f1090`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e4f1090b1562d9a23bee257192c4881b2dbf9750))

- **deps**: Update niniyas/ntfy-action digest to 28b287a
  ([`3df8ae7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3df8ae723a70399f3a68273cff615b4955c2fc95))

## v1.20.2 (2026-07-12)

### Bug Fixes

- Auto-sync application versions from infrastructure
  ([`83636d0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/83636d0dffa60a8ae2c1a7afdc4f9ee5101eafb7))

- Auto-sync application versions from infrastructure
  ([`6b74672`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6b74672e603cfa98c495c74f71b3975766373b48))

- Auto-sync application versions from infrastructure
  ([`79f4ed1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/79f4ed1e6e368ca805f9e9d14095792a19d640c6))

- Auto-sync application versions from infrastructure
  ([`95bd90b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/95bd90b15730abaac68b96cb723e0b2b902fc498))

### Chores

- **deps**: Update dependency python-semantic-release to v10.6.0
  ([`14adbe6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/14adbe6652f233efa16a7f9ffbe9d49b5308e456))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 0091706
  ([`ef0f330`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ef0f330acf1b137f666202db1d08dec9f28bb939))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 119e8b9
  ([`21223aa`](https://gitea.alexlebens.dev/alexlebens/docs/commit/21223aadeaef6ee5d76ac062c4137a7e87dc2911))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 14cbf4b
  ([`695ebeb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/695ebebdfb5d69aa43e01ce5a9d9745d2d3ca47c))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 1e4511f
  ([`52167eb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/52167ebfb879b9f731f329f0833c1d325236cc5f))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 2021e64
  ([`e10dc98`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e10dc9872074a0209c43d324c05a42da34382b96))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 27cc8d4
  ([`fb12acf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/fb12acf13af6bcd8753426da00110175a3bb3237))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 298ba0d
  ([`03be50b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/03be50be6a476297a9f3a6f806afa09daa893527))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 3058733
  ([`85866af`](https://gitea.alexlebens.dev/alexlebens/docs/commit/85866af69ce293a9c858548fa756ade1a0492c02))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 39182d1
  ([`9ae8cf6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9ae8cf6fafd5eb24aa007e02650c14240dbfdc04))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 3c9169d
  ([`4357898`](https://gitea.alexlebens.dev/alexlebens/docs/commit/435789865ac63cb84bbbd71f63b233c4605d6770))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 62cb57d
  ([`5edd94a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5edd94a1fd902633f2c28c0d3e21158fc9efbd1e))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 6658b0d
  ([`742c9b0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/742c9b06901c40793cff6042fb15bd654e44433e))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 694c17b
  ([`42fda17`](https://gitea.alexlebens.dev/alexlebens/docs/commit/42fda175019008ee60f33fcc0b0060f72eefafaa))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 71f9c23
  ([`3c5783b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3c5783b1498f3ab48dace76b5919ebdec8e5de84))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 72a5318
  ([`41c7d05`](https://gitea.alexlebens.dev/alexlebens/docs/commit/41c7d050906d587ef434a74e20357b69fd367967))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 890c7e5
  ([`97cfae3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/97cfae31a7a5fc88546c3cf4210537a9d8422ece))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 979535e
  ([`38761c7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/38761c78b6865d27df5cad8d65aa55c78eeb5e61))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to b0cd590
  ([`1072a35`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1072a3507ca4eacd444c479e9443cdaf38566b6c))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to b39de60
  ([`954356d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/954356de26f0f6f0c93441555e593da975c8ba5b))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to f35c9b7
  ([`379234a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/379234a7c8a14b1bfeb8e81131330d9db4623f89))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to f739ea4
  ([`0432092`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0432092636b6950afddfe78d95b299bbc1e15c72))

## v1.20.1 (2026-07-05)

### Bug Fixes

- Auto-sync application versions from infrastructure
  ([`678e3b4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/678e3b4176c4a06ada331daca76baed3dd834657))

## v1.20.0 (2026-07-03)

### Chores

- Auto-sync application versions from infrastructure
  ([`5b62539`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5b625394a8b28444772a3b63d63a4aab1ba4b23b))

- Auto-sync application versions from infrastructure
  ([`80e3614`](https://gitea.alexlebens.dev/alexlebens/docs/commit/80e3614cbe9afcb080f56a107dc32f91eddcc61e))

- Auto-sync application versions from infrastructure
  ([`9ada137`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9ada1375647f86006910e0a2965ced8c782b4a0d))

- Auto-sync application versions from infrastructure
  ([`6897d40`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6897d408d6451c8c533b70572c3aa36acbe57fc0))

- Auto-sync application versions from infrastructure
  ([`3102f94`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3102f9465cc6fede4a34ea93f44e31b5bdf18e74))

- Auto-sync application versions from infrastructure
  ([`87579cd`](https://gitea.alexlebens.dev/alexlebens/docs/commit/87579cdd289ae00e7cfdce49bb89fcb2aa5099fd))

- Auto-sync application versions from infrastructure
  ([`c828ac1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c828ac1dc6209c1f0993aa8ff44d2d5f4d45cc39))

- **deps**: Update docker/build-push-action action to v7.3.0
  ([`5049851`](https://gitea.alexlebens.dev/alexlebens/docs/commit/50498510244b052e49ae3eee45f896fcc3d0010c))

- **deps**: Update docker/login-action action to v4.3.0
  ([`03a4458`](https://gitea.alexlebens.dev/alexlebens/docs/commit/03a445849b8e5e0e0d526e9cd11f3045de1ec4bc))

- **deps**: Update docker/login-action action to v4.4.0
  ([`958e363`](https://gitea.alexlebens.dev/alexlebens/docs/commit/958e363638e5337f8807845be1aababcc7eba44c))

- **deps**: Update docker/metadata-action action to v6.2.0
  ([`771e282`](https://gitea.alexlebens.dev/alexlebens/docs/commit/771e28242829e594398b67ca5faa4789cf0e91db))

- **deps**: Update docker/setup-buildx-action action to v4.2.0
  ([`c144b4e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c144b4ea73ed476ce09e9bc79b8dd235743cd515))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 12655c9
  ([`138e87b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/138e87b568cfd78db904d9634ced631f506427eb))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 1381824
  ([`98e8440`](https://gitea.alexlebens.dev/alexlebens/docs/commit/98e844092c239f648508cce2c17820cbc2c7e8a4))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 1618506
  ([`2379405`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2379405645381f1c9424e9b268f37777b993224a))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 215543f
  ([`61735d7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/61735d7d6d1004a47667e64362a37d2cb094b808))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 37be0bc
  ([`bbfab88`](https://gitea.alexlebens.dev/alexlebens/docs/commit/bbfab883f3777a1a49301d04a5b346ad3ef60682))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 37ff630
  ([`dd7c220`](https://gitea.alexlebens.dev/alexlebens/docs/commit/dd7c22059445cd25abaa4e025a7c9d2a7e26e6e2))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 6e216cd
  ([`4b17780`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4b17780bb2bbbc01af7e921e69a3d90b9d506df8))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 78e9bd5
  ([`6ca0bd0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6ca0bd04bd2dbdbf87ebc37a12e1a5dc360ec330))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 849d7df
  ([`dd77f5b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/dd77f5b503f5d92885ce3bf93b70d2b690e343e1))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 984194f
  ([`6c72bfa`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6c72bfa6048b6355009c483025959d246f5970f3))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to a29a3c7
  ([`d866e42`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d866e42617e7ece54d6c7e5686bc4063735db414))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to c37a4c0
  ([`23f038f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/23f038fb5ed671776e74122a01da019ebc89981e))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to c42ddca
  ([`11bb5cf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/11bb5cfec65287cf5f987e8b148027617f157448))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to e5c5939
  ([`6d3d0ab`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6d3d0abdf5819103946d15d9beb16febcc064788))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to eed860d
  ([`24b819e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/24b819e31ba9819f130229078b2ad00c5eea059b))

### Continuous Integration

- Set sync docs to make fix commits
  ([`4c188db`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4c188db4edc6e5e3189e7b8b400131f799b8df46))

### Features

- Trigger minor release
  ([`d02a94b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d02a94b5a69f86f8fd1c650c1cc02cd4579ab1ab))

## v1.19.0 (2026-06-26)

### Chores

- Auto-sync application versions from infrastructure
  ([`a170fc9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a170fc952197155b96a47885614f3418088e42da))

- Auto-sync application versions from infrastructure
  ([`66ef6c9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/66ef6c9047f6af5871b1ca67324e929ce4c1893c))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 51a9a1e
  ([`f0569bb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f0569bbaf18706d8ad62850174b7dfac528c2c8d))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 5ff1e93
  ([`cc7df29`](https://gitea.alexlebens.dev/alexlebens/docs/commit/cc7df29179ea8733b1f3d392f3c7434509c50d03))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 6a5475c
  ([`63be3bc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/63be3bc71e679e6b556c9bf100cc3613569ea1c7))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 9065c77
  ([`c384738`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c3847380bcf19d223062c94c83ad8b7069171135))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 9e7084c
  ([`2a6d4fb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2a6d4fb52b68fa1f11dea007a5476622654267e1))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 9f9a0b9
  ([`ed7cfcc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ed7cfcca22047960b47828d7baf4a57d71a58ffd))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to c693a8d
  ([`26edf3b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/26edf3b66f71263826682300a453c77d657e35f3))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to e7154e5
  ([`c78cbbe`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c78cbbeb6e5cecdbae7c3af308bf66852467a160))

### Features

- Add docs for helper script
  ([`cc548a2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/cc548a20da0eefb48202066c23a2a7149ec09cfb))

## v1.18.0 (2026-06-25)

### Bug Fixes

- Link to shelly plug
  ([`ade2dc9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ade2dc9d0974d6d63473328110407315142d34b7))

### Chores

- Auto-sync application versions from infrastructure
  ([`1fc8a36`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1fc8a36157b0b64361ca6c258f118887244d5405))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 5159fec
  ([`e2d0201`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e2d02017e752ec9dec0ff43bd1f52d0b6abf3b45))

### Features

- Add hardware section and docs
  ([`1b79c8a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1b79c8a078caaa3ef708a2806dbb056cee79e2dc))

- Add more linking
  ([`c33f031`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c33f03103f262f351458ca2e9d6e7a15278ae5cd))

- Spell check pass
  ([`2f12bde`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2f12bdec54aa5bdf59c045ee83881f37c8be5f1d))

## v1.17.0 (2026-06-24)

### Chores

- Auto-sync application versions from infrastructure
  ([`ab39d84`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ab39d842cd9842db6c76c8972768d4738a273047))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 822dcc0
  ([`be29aff`](https://gitea.alexlebens.dev/alexlebens/docs/commit/be29aff47b382afa58c58f1464a8d318da5d49c8))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to dd3163b
  ([`ce742aa`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ce742aac932cdce30396be168eaf6c49f326edc9))

### Continuous Integration

- Fix reference
  ([`a286ab7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a286ab70b9e902c2e81fcb8d98fda1061fa351f0))

### Features

- Add simple fade effect on page transitions
  ([`68fed5c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/68fed5cd1d41dc7a938664dc980ff05829b8eb43))

## v1.16.0 (2026-06-23)

### Bug Fixes

- Wrong path generation
  ([`6355856`](https://gitea.alexlebens.dev/alexlebens/docs/commit/63558567cc596e9e57851cd2a5b6566899167895))

- Wrong path generation
  ([`d67fbd0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d67fbd0a33913b1d54055cc4c5a57213f0b8caf4))

- Wrong path generation
  ([`6abc1b1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6abc1b19ae7d8c4659cda35e68f84a4d98fa5b27))

- Wrong path generation
  ([`74e0275`](https://gitea.alexlebens.dev/alexlebens/docs/commit/74e0275b136ad27aad615252a4370ddcc77ecf05))

- Wrong path generation
  ([`83b94dc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/83b94dcc2dbb0145f2cf733373f3bbe11159e8c8))

### Chores

- Auto-sync application versions from infrastructure
  ([`26ef1de`](https://gitea.alexlebens.dev/alexlebens/docs/commit/26ef1de1ef833ed99f8e14792fc2a84c2fde79c4))

- Auto-sync application versions from infrastructure
  ([`d0f3f7c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d0f3f7c861b5041981bd62314d17b10a45b3083a))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 0c7e6b5
  ([`03ff05c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/03ff05c6968d6bb44995adc1dc1d798f73f6ba2e))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 8bba018
  ([`b49ff68`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b49ff680a5f8885ebfbc320dcbbcccdb1a91d0b7))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to a9fc5b7
  ([`77b431a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/77b431a0140701b3c484242550f84bbf1bf05d75))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to c711415
  ([`0cdfcec`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0cdfcec5ae6af90e850ab80f7ef2dade569179d8))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to d9c8bc1
  ([`56ae151`](https://gitea.alexlebens.dev/alexlebens/docs/commit/56ae151034a6bf9347360b5a8986f2545134d4ad))

### Features

- Add lazy loading
  ([`d9746cc`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d9746cc09f7a98b35a1a7b5ffcef423232d15e16))

- Organize index pages
  ([`e9ece76`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e9ece76f24df1bfeda7373050d4d3db31646a6b3))

- Rename paths
  ([`bd46173`](https://gitea.alexlebens.dev/alexlebens/docs/commit/bd461731ffb56fbb4665b8f5f5ebf2d9b4b49371))

- Rename to Guides
  ([`0f47167`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0f47167c600e6f56a11f56cdb119977ac42a8cde))

- Update docs
  ([`9d0e82e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9d0e82e10b18fd6839320679900c10dc001d7c16))

## v1.15.0 (2026-06-22)

### Chores

- Auto-sync application versions from infrastructure
  ([`8800c6f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/8800c6fcbfa77a674e20f92933061e3297515977))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 52a4d9d
  ([`e955823`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e9558235f5524aa09fb39c3ab2551ed6eb67c38b))

### Continuous Integration

- Allow tests on md changes
  ([`48aedcf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/48aedcfda0a8413162dd6656da1837dfa9bdc6eb))

- Remove if check on build step
  ([`724e2c8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/724e2c877e07b600b9b1865135384f77c19ac704))

- Rename job
  ([`15b99c0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/15b99c0974c1934bf1571f6fcab36e6b44bb88f3))

### Features

- Change releases to use main branch, tiggered weekly
  ([`c4feda7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c4feda75cf8b76cf1a22a533b00e7ccb6d3be614))

## v1.14.0 (2026-06-22)

### Bug Fixes

- Fix links
  ([`293d330`](https://gitea.alexlebens.dev/alexlebens/docs/commit/293d33087c01f1317802ee1d66773b72fafe8f15))

### Chores

- Auto-sync application versions from infrastructure
  ([`42731e3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/42731e3cef5d046c70cce2097cefe6f624fb63a0))

- Auto-sync application versions from infrastructure
  ([`0643d79`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0643d79de7a5230f515dd9eaec630e32e1eca571))

- Auto-sync application versions from infrastructure
  ([`74025c1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/74025c1582991bfca13945e7d370d74b2ce8c0f0))

- Auto-sync application versions from infrastructure
  ([`63f0a7b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/63f0a7b545b782436849022e9dfaba3284e50203))

- **deps**: Pin dependencies
  ([`3c2e8c2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3c2e8c254a50f80796195e02ddd8b0d63ea8d150))

- **deps**: Update docker.io/zensical/zensical docker tag to v0.0.46
  ([`dcd4f6e`](https://gitea.alexlebens.dev/alexlebens/docs/commit/dcd4f6e6278069846768f5adf0e771ece1fc2a6d))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 14cc37c
  ([`5aa645b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5aa645b1b0dd0f313a95cba1e18a81dff986217b))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to fa30ad5
  ([`fa9bef2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/fa9bef27abafcc8110716ac1b4443b68c98e9d96))

### Continuous Integration

- Add guarddog and checks
  ([`40e707f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/40e707f056f4e0b6b0e6f8569cdb9700031ad0d9))

- Add guarddog, checks, merge release jobs
  ([`6397e8a`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6397e8a609078846705873dbdb6391cdb7c64b47))

- Add root dir to check and include on sync docs
  ([`f735dab`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f735dab7cdeca89c518db88f9884cbf924e40ca4))

- Change naming
  ([`bf62ceb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/bf62cebf6b73db88446324d1e8a11fd44c7be4e5))

- Fix name
  ([`eda62e6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/eda62e6898ac89920f26a948e12320da2c5c06cd))

- Include link checks on sync docs
  ([`a1ceacf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a1ceacfe834f09d9fbf3cec0e4d24f2563898968))

- Release early sunday mornings
  ([`42e83f5`](https://gitea.alexlebens.dev/alexlebens/docs/commit/42e83f5d9f2a3c6f4cec1807d0ffedc1152f8acf))

- Remvoe test links on sync, run build after instead
  ([`2b55c61`](https://gitea.alexlebens.dev/alexlebens/docs/commit/2b55c617df31b103d1aba14bf27977f9b429461e))

- Run sync daily
  ([`7f06494`](https://gitea.alexlebens.dev/alexlebens/docs/commit/7f064943dbd3dd3a493b9a4734b073b23a662478))

- Tool install semantic
  ([`6b92cd6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6b92cd6c4b537c5fef8df0ca4277660bd90deb6e))

- Tool install zensical
  ([`6fd35ca`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6fd35cae01df8ad34ef555cbd210e4f9b5400fea))

- Update cache handling
  ([`3b77564`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3b775649348d87d9dc53f7eb0505f6fd55d6969a))

### Features

- Add archive function for removed applications
  ([`1179953`](https://gitea.alexlebens.dev/alexlebens/docs/commit/11799532da2e75eefd08d14f11cce3158a228367))

- Add kaneo
  ([`c482283`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c4822831c4e0c150349b6ff4e374cfbaedc98810))

- Do not include .md at the end of links
  ([`ae696af`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ae696af40953f7ad70374d37e5b42f09bde6f9bc))

- Remove reference to mdx files
  ([`0b39d3d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0b39d3d82e59ad5ec880edd18f655fbd15076f96))

- Update internal links
  ([`c0e2162`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c0e2162611dd1542e59bd941b463d6b6c9c48ab0))

- Update lock
  ([`79a4685`](https://gitea.alexlebens.dev/alexlebens/docs/commit/79a4685afb36430f74d87afc18719badcc7c2263))

- Update README
  ([`dc3c42f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/dc3c42f17404008f85a3f2e640b3c2f8b63e9f62))

- Update README introduction
  ([`6948263`](https://gitea.alexlebens.dev/alexlebens/docs/commit/69482639844372b2a4dc63449c19f073c131e32b))

## v1.13.0 (2026-06-20)

### Bug Fixes

- Wrong path to link
  ([`ace1c46`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ace1c46a8d80a13c33394c1587bca640d9feeac4))

### Chores

- Auto-sync application versions from infrastructure
  ([`100d63c`](https://gitea.alexlebens.dev/alexlebens/docs/commit/100d63c1115b43e7b485e9f1665b84bf6b459d73))

- Auto-sync application versions from infrastructure
  ([`f2f1c0d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f2f1c0d616920c96dcd6c476737dc55f46f2d3d8))

- **deps**: Update actions/checkout action to v7
  ([`67b51d6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/67b51d68a2611e299cae43b72e8f149464c300b0))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 04931b2
  ([`1f5c7bf`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1f5c7bf945609d42e539f75ba06922211de097c8))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 1751c3c
  ([`3067659`](https://gitea.alexlebens.dev/alexlebens/docs/commit/306765961d2aaf1fff803e7fa9b41302036ee86f))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 1f7eddc
  ([`2423586`](https://gitea.alexlebens.dev/alexlebens/docs/commit/242358619b0600ccd6411443538256fdb81dcf0f))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 393b69e
  ([`38eab33`](https://gitea.alexlebens.dev/alexlebens/docs/commit/38eab331121e7e890f9f147aca183e0a8fddcd02))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 47831f7
  ([`c21d9f6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/c21d9f68e8384413b34f89e850277d030eb68ae9))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 498de63
  ([`0f24824`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0f2482428915a88da7b85be8ef85ec8100e0e562))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 6a173a9
  ([`5eeca83`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5eeca8311dfdc19f2bffea36146f2c236663a84b))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 7d6049f
  ([`e0b15ea`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e0b15eaa44cd604fcc36afd8e8625e8aa4072f65))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to 85b0f31
  ([`4d08079`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4d080798134231d0155346feb5c95d61ee394a60))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to a25ce0e
  ([`f640304`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f6403041a52f78098e8c98c6e94c750824afee4f))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to aa3af52
  ([`4cd1b65`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4cd1b65f1a6b02416bd281b588bfd888f6311620))

- **deps**: Update ghcr.io/renovatebot/renovate:43 docker digest to bd6dc28
  ([`ffb2e8f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ffb2e8fc6539d5d2b254b343c26410e81cfa4a20))

### Continuous Integration

- Merge renovate updates
  ([`df4ef83`](https://gitea.alexlebens.dev/alexlebens/docs/commit/df4ef83441f08cd1dacf372ea2d6a2fbead64e78))

- Reconfigure
  ([`3ab4423`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3ab4423cfb829d1365278646afb25d6e0327d423))

- Run weekly
  ([`f7b8d9b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f7b8d9bd7b96e8f385f3ea0b119deb7a06b50058))

### Features

- Rebase
  ([`fd14592`](https://gitea.alexlebens.dev/alexlebens/docs/commit/fd145920a8175a0c4f233a122f7a2bdd731f0f1d))

- Remove name from title
  ([`3ecad97`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3ecad97b70c5520ecb5346f9c4d4647f9304c91c))

- Update docs
  ([`83a55da`](https://gitea.alexlebens.dev/alexlebens/docs/commit/83a55dabafe23529b402f41b1a8fcb081c717481))

## v1.12.0 (2026-06-13)

### Chores

- Auto-sync application versions from infrastructure
  ([`db4a8c1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/db4a8c1f75b11fd167602d02a8760adcedf0ac6d))

- Auto-sync application versions from infrastructure
  ([`b6c813f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b6c813f8524b94b4c0c56e969343ef22ada865da))

- Auto-sync application versions from infrastructure
  ([`0f44b57`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0f44b5783c8ce4f96680cdb3477c680f75e3a4b3))

- **deps**: Pin dependencies
  ([`cd2d633`](https://gitea.alexlebens.dev/alexlebens/docs/commit/cd2d633af44c377c113a06bf62b1a931561cebd8))

- **deps**: Update astral-sh/setup-uv action to v8
  ([`f48eda6`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f48eda65cc69221fc1f9cb24d659b7064f79aba7))

### Continuous Integration

- Fix ref to release
  ([`b0ebd92`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b0ebd9299fdf5f94728f0c9eb239bddba609b54b))

- Reconfigure
  ([`3d795be`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3d795be1d2ed14290db5adc4a94aec68478872c9))

- Remove schedule
  ([`5fbb415`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5fbb4159628323e8aaf7b7f25e76b806fb0bd1a9))

- Rename workflow
  ([`a9ec912`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a9ec912fc738fff054fc793ed5a0300cfe32ed0a))

### Features

- Add classes for grafana and app buttons
  ([`4a1731b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4a1731bb69d157518f12c9846fdd4cc24b916b69))

- Add grafana class to buttons linking to grafana
  ([`3c55ec9`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3c55ec9b4da1c0636a2ac51af3fe1bfde9fc4a4a))

- Add links to app docs
  ([`b0d2060`](https://gitea.alexlebens.dev/alexlebens/docs/commit/b0d20607ea7199fc5b1108c8907447c4467b828d))

- Add prettier config
  ([`d88ffd3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d88ffd32946ff8064f7188035836719b1a434793))

- Add script to parse helm charts and add to the app's documentation
  ([`9261c3b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/9261c3bf4263856f7137eb1ed95cdc35507670af))

- Add shadow and space to buttons
  ([`603e2f7`](https://gitea.alexlebens.dev/alexlebens/docs/commit/603e2f7d7ec92c6ea06753ccfd7e31db7cc41589))

- Add sync docs to release
  ([`02e6d89`](https://gitea.alexlebens.dev/alexlebens/docs/commit/02e6d89a61419d70c4b0a431899740bdd9cc240d))

- Change accent colors
  ([`63407a1`](https://gitea.alexlebens.dev/alexlebens/docs/commit/63407a1b7379f12e64c1368fb97a3611a9ad9ce0))

- Change dark mode to dark green
  ([`23a33fe`](https://gitea.alexlebens.dev/alexlebens/docs/commit/23a33feb0bb42eb63c5f4baf1614c2362b4868c8))

- Change home page
  ([`4590927`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4590927b64fcbb62216bd2d2f57aa32c55db0bb8))

- Generate links to guides
  ([`3befe36`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3befe3687fd51ec49beb98138fc4e76fdced9a12))

- Make hover more sublte
  ([`5612d63`](https://gitea.alexlebens.dev/alexlebens/docs/commit/5612d6323ef0c6d967681fbae52866e8b71542c6))

- Move issue to its own doc
  ([`d8b3547`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d8b354750ea0b1cbe87eee2f3ea95fb1e99a7d26))

- Name the link buttons after the hostname
  ([`409ff52`](https://gitea.alexlebens.dev/alexlebens/docs/commit/409ff52292e189c95985fc4d6c0eeee8a826e042))

- Open external links in a new tab
  ([`6820503`](https://gitea.alexlebens.dev/alexlebens/docs/commit/6820503217a44d010f78ca03f494d22e626c60d2))

- Organize 3d printer docs
  ([`d437d9b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d437d9b288ff1d5480fe29efeda87bd82215a51a))

- Set workspace tabs
  ([`17455fb`](https://gitea.alexlebens.dev/alexlebens/docs/commit/17455fb6e707dbd951604a494a5f4b7d5d0c5c6c))

- Sort endpoint buttons
  ([`022b469`](https://gitea.alexlebens.dev/alexlebens/docs/commit/022b469c9b679b07f0a7d431d0c1cb66b737c79b))

- Sync docs
  ([`21d1d6b`](https://gitea.alexlebens.dev/alexlebens/docs/commit/21d1d6b0db222fdde43cccd7e1041e1fffb587aa))

- Update grafana links
  ([`1b65350`](https://gitea.alexlebens.dev/alexlebens/docs/commit/1b65350875271d0ee97c4a3a7564dbc67de09adb))

- Update remaining docs
  ([`e899cec`](https://gitea.alexlebens.dev/alexlebens/docs/commit/e899cec476b50128d477d23e7c02751c4615fedb))

## v1.11.0 (2026-06-11)

### Continuous Integration

- Reconfigure
  ([`df49832`](https://gitea.alexlebens.dev/alexlebens/docs/commit/df4983212cc08260449ad61406a56e5a0e19c616))

### Features

- Add index for applications
  ([`4d260c3`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4d260c342ff8a6f5af8db20baad8928cc7f50c3a))

## v1.10.0 (2026-06-11)

### Features

- Add cert manager
  ([`f396169`](https://gitea.alexlebens.dev/alexlebens/docs/commit/f396169f5aa4c57e939192b3fea8f54b742145c6))

## v1.9.0 (2026-06-11)

### Continuous Integration

- Only run on pr merge
  ([`64367b8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/64367b84c2db40f47c3cf4df4dcf5e1f293a97ad))

- Reconfigure
  ([`0a0b0a0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0a0b0a017bc2809946f83cfcff42f56d53537f33))

### Features

- Add bazarr
  ([`4535112`](https://gitea.alexlebens.dev/alexlebens/docs/commit/4535112b225a2a40b6e0b429269b6712a4982f67))

- Add blocky
  ([`71ab3ac`](https://gitea.alexlebens.dev/alexlebens/docs/commit/71ab3acb11c2bf2cb7182e97f63559675f52ae79))

## v1.8.0 (2026-06-11)

### Continuous Integration

- Reconfigure
  ([`667304d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/667304d2b6d01125a5bef16c252887029b98a503))

### Features

- Add backrest
  ([`983d6e2`](https://gitea.alexlebens.dev/alexlebens/docs/commit/983d6e239e1001d3a1dc583a46f94b3f87df11b6))

## v1.7.0 (2026-06-11)

### Continuous Integration

- Reconfigure
  ([`0b3faf8`](https://gitea.alexlebens.dev/alexlebens/docs/commit/0b3faf894c42062e0742b4fcb2e94e2b6617d628))

### Features

- Add authentik
  ([`3afbad0`](https://gitea.alexlebens.dev/alexlebens/docs/commit/3afbad0ccfa2820711c6f4f7467e53cffe4c7f3c))

## v1.6.0 (2026-06-11)

### Continuous Integration

- Reconfigure
  ([`a91a7ab`](https://gitea.alexlebens.dev/alexlebens/docs/commit/a91a7ab1f072a66a31680b8657e971b83b83bd75))

- Reconfigure
  ([`27b452f`](https://gitea.alexlebens.dev/alexlebens/docs/commit/27b452f9738fdc15685335d990c07c4f4e7b8252))

- Reconfigure
  ([`ca72b8d`](https://gitea.alexlebens.dev/alexlebens/docs/commit/ca72b8dc6b482fd9511b46bb5ff6ff67b870233f))

### Features

- Add audiobookshelf
  ([`d7c8eb4`](https://gitea.alexlebens.dev/alexlebens/docs/commit/d7c8eb441c0be34f252b953b969774f90f64eda1))

## v1.5.0 (2026-06-11)

### Continuous Integration

- Reconfigure
  ([`b8906b3`](http://gitea-http.gitea:3000/alexlebens/docs/commit/b8906b326e3baff328095703cdd95315a952e73f))

### Features

- Add argocd
  ([`644f4fd`](http://gitea-http.gitea:3000/alexlebens/docs/commit/644f4fd00c8aa623e680617235b875e662bf4de9))

## v1.4.0 (2026-06-11)

### Continuous Integration

- Reconfigure
  ([`1d4f102`](http://gitea-http.gitea:3000/alexlebens/docs/commit/1d4f102478de8e07bc0911297dd92d3ffefef4e7))

### Features

- Add actual
  ([`f1af096`](http://gitea-http.gitea:3000/alexlebens/docs/commit/f1af096693cf2bafa6707a0659c1f91f2596bd0a))

## v1.3.0 (2026-06-11)

### Continuous Integration

- Reconfigure
  ([`c4e6e3a`](http://gitea-http.gitea:3000/alexlebens/docs/commit/c4e6e3a4952210d22bb1a0f084d47c1a0e69976c))

### Features

- Remove examples
  ([`80fe5ee`](http://gitea-http.gitea:3000/alexlebens/docs/commit/80fe5ee635bf620fad8dd664099365a85cc42e6b))

## v1.2.0 (2026-06-11)

### Continuous Integration

- Setup git user
  ([`fa23227`](http://gitea-http.gitea:3000/alexlebens/docs/commit/fa23227a63b8e868019a9a9a29d0f634996b7746))

### Features

- Use image
  ([`75ae9dd`](http://gitea-http.gitea:3000/alexlebens/docs/commit/75ae9ddd6866a10253d4bc58742b6185dbeb6563))

## v1.1.0 (2026-06-11)

### Bug Fixes

- Markdown indentation
  ([`eecbea7`](http://gitea-http.gitea:3000/alexlebens/docs/commit/eecbea7fb077ab9c8b9a0ce7f15e64fa1676f0f5))

### Continuous Integration

- Update outputs
  ([`9c01b44`](http://gitea-http.gitea:3000/alexlebens/docs/commit/9c01b442412a58dd8611dc56afefc9751a26ffc6))

### Features

- Update 3D printer docs
  ([`628fd7a`](http://gitea-http.gitea:3000/alexlebens/docs/commit/628fd7a8ad99366b6b27638a35148cf245797d47))

- Update image style to create option for no shadow
  ([`9acf964`](http://gitea-http.gitea:3000/alexlebens/docs/commit/9acf96463a6de47ae37e8c4e40086f73eaa4e160))

## v1.0.0 (2026-06-11)

- Initial Release
