# Repository and branch inventory

Git evidence observed at `2026-12-30T05:05:40.976519+00:00`. Audited with `make workspace-status`, `make workspace-fetch CONFIRM_FETCH=yes`, Git worktree/ref/status inspection, and the authenticated `gh-unduguvero` account. All nine primary checkouts were clean on local and remote `main`. GitHub reported `main` as the default branch and zero open pull requests in all nine.

| Repository | Remote main | Remote staging | Remote develop | Main push CI |
| --- | --- | --- | --- | --- |
| uvse-api | `2ea3b0f394cc211901a10b04773c11a74ea2eab5` | `ef1950d6211f6745022c4bd095fb11af1b570a24` | `c88cfa2f1f27b466ccec359bc1dd6aeccca6d492` | [49337526573 passed](https://github.com/unduguvero/uvse-api/actions/runs/49337526573) |
| uvse-mobile | `6e187ca78ae532f02639ae450c216a2a933e87ac` | `9bdca46c591c5b268e1d9b583e9459f196e393e0` | `c480a1c7a6a4c645832ca1315a96f54c507d32bb` | [50417586421 passed](https://github.com/unduguvero/uvse-mobile/actions/runs/50417586421) |
| uvse | `6e0ac110bf3ad84612050512832c49d3f4b19b6e` | `35ec9ce15ec5e218528890f6b3dd469c67c15111` | `9fe10033db8a933302d1d39199a6558ea9c5bdee` | [48326245630 passed](https://github.com/unduguvero/uvse/actions/runs/48326245630) |
| uvse-web | `6344b9e34a3e4618219a256a9a9ce9e224fb38da` | `f472e597ef2810074e3121d71e37bf2b44fd8c1d` | `c580bb97a4548a40c672b0318c0020d68a478f2d` | [48326242358 passed](https://github.com/unduguvero/uvse-web/actions/runs/48326242358) |
| uvse-site | `256edbf17b6d2074d54e51331e1e7088c4ef5353` | `899aabcef7cb17e02023189f73a80a182f4a4b9f` | `8d3e822edd206244ef1c45eb71d5afb70047d435` | [50401502101 passed](https://github.com/unduguvero/uvse-site/actions/runs/50401502101) |
| uvse-nativekit | `745049dfb5018506ffae8a2b2a4f58e054f77845` | `fdbdf66249977a88948e47b9d17aadee5d8a17fe` | `5ed20145efb36bfa89779a68eabed750e51fb571` | [48337978388 passed](https://github.com/unduguvero/uvse-nativekit/actions/runs/48337978388) |
| uvse-surfacekit | `3e79f11fd970d5bdc269d3a0a70278df7375b8d4` | `e855832e631db119482c93ea38ef76270856700e` | `6497848199611adee24574d0912074fa2b4da4ed` | [48326242837 passed](https://github.com/unduguvero/uvse-surfacekit/actions/runs/48326242837) |
| uvse-design-tokens | `dbb482fcc5d0af69886d86e4ff81e48e69ef1bdf` | `e5c447abc207a0b152d9594931810c5a4ab07947` | `f92fa19a54e5d7f8ae8d8ae0b6d80431100136a4` | [48326243537 passed](https://github.com/unduguvero/uvse-design-tokens/actions/runs/48326243537) |
| unduguvero-workspace | `6e52f689a77cd30ae70027c92404fe0e65b65443` | `465dc03e010ab817ff6a293a9750fa5892427b9b` | `802e87b33d732e5d6c25d4f6b49458d94cdc51ea` | [48344984857 passed](https://github.com/unduguvero/unduguvero-workspace/actions/runs/48344984857) |

| Repository | Registered worktrees | Dirty worktrees | Stashes | Branch-reachable unpublished commits | Prunable worktrees | Main-only / develop-only commits |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| uvse-api | 53 | 2 | 0 | 415 | 0 | 4 / 458 |
| uvse-mobile | 25 | 0 | 0 | 55 | 0 | 6 / 91 |
| uvse | 2 | 0 | 0 | 232 | 0 | 2 / 0 |
| uvse-web | 2 | 0 | 0 | 1 | 0 | 7 / 0 |
| uvse-site | 2 | 0 | 0 | 1 | 0 | 3 / 0 |
| uvse-nativekit | 2 | 0 | 2 | 1 | 1 | 4 / 0 |
| uvse-surfacekit | 1 | 0 | 2 | 0 | 0 | 9 / 0 |
| uvse-design-tokens | 1 | 0 | 0 | 0 | 0 | 9 / 0 |
| unduguvero-workspace | 1 | 0 | 0 | 3 | 0 | 6 / 0 |

No merge, rebase, cherry-pick, revert, or bisect was detected in accessible worktrees. Full branch tips, local tracking differences, worktree states and commit IDs are recorded in the ignored private `baseline-git.json`. Existing linked worktrees, stashes, unpublished commits and feature branches are preserved. Deleting or pruning requires separate owner authorization.

## API and Mobile topology

The API main-only side is four lifecycle merge commits. The Mobile main-only side is six lifecycle merge commits. Both staging tips are ancestors of main with the same main tree. The development trees carry substantial real changes relative to main, 486 changed files in API and 111 in Mobile. The seven other repositories have equal trees across all three lifecycle branches. Their backed-up local development references may lag the fresh remote references.

| Repository | Merge base | Candidate tree | History-only reconciliation commit |
| --- | --- | --- | --- |
| API | `5dd78085821b92fc1ec7ae64884aef43a1d5f474` | `f4690a5102f33d9f0216b1ded06401ccb22cdb96` | `382743bd44074877b9b8cd62bbc9d3392606a251` |
| Mobile | `e6f2179d1404e4dbe5f739da39d1a2b2b8b7dcbf` | `d18a91d18ed9caa79247c358864307e92cab5a8a` | `f5bfbf1e7d432a540e1b3c63dab09d24f78a5c67` |

Git merge-tree predicted a clean merge of each main into develop. Each committed merge preserves both parents and reproduces the original December 28 development tree exactly. The December 29 work remains separately inventoried and its distinct SHAs retain their own evidence. See [API candidate](https://github.com/unduguvero/uvse-api/pull/30) and [Mobile candidate](https://github.com/unduguvero/uvse-mobile/pull/32).

Mobile’s exact dependency-patched tree is on [staging via PR #33](https://github.com/unduguvero/uvse-mobile/pull/33) and [develop via PR #34](https://github.com/unduguvero/uvse-mobile/pull/34). The API contract matches it. The current Mobile Welcome patch advanced through [develop #35](https://github.com/unduguvero/uvse-mobile/pull/35) and [staging #36](https://github.com/unduguvero/uvse-mobile/pull/36). Both lower branches hold the exact signed Mobile tree. The API stage PR selected the same content tree as the passed safeguards run and deployed archive. The branch had no required GitHub check rule. Its static and PostgreSQL 16 rechecks passed before merge. PostgreSQL 17 lifecycle jobs repeated independently and remain distinct from the already passed exact source run. Core main promotion still depends on the remaining acceptance evidence. [API develop #31](https://github.com/unduguvero/uvse-api/pull/31) · [API staging #32](https://github.com/unduguvero/uvse-api/pull/32) Ancestry-only synchronization for the other repositories must preserve any unpublished local commits.

## Branch alignment and cache cleanup

Ancestry-only fast-forwards aligned `develop`, `staging` and `main` for Web, NativeKit, SurfaceKit, design tokens and workspace management. Site documentation advanced through [develop PR #13](https://github.com/unduguvero/uvse-site/pull/13), [staging PR #14](https://github.com/unduguvero/uvse-site/pull/14) and [main PR #15](https://github.com/unduguvero/uvse-site/pull/15). The lower branches now match site main `29f49b10c1a5c024e6a4d43af02880f46627c709`.

NativeKit dependency updates and example compatibility fixes passed libraries and bundles through [develop PR #20](https://github.com/unduguvero/uvse-nativekit/pull/20), [staging PR #21](https://github.com/unduguvero/uvse-nativekit/pull/21), and [main PR #22](https://github.com/unduguvero/uvse-nativekit/pull/22). All three branches now have tree `bd24d4f42619442f6f662a7bf6ca9d3720413a8b`. The clean local main was fast-forwarded to the verified remote.

Two additional Mobile worktrees retain scoped commits outside the signed candidate. `02ff54550f5c31d8814559923cfd6583bca4afcc` refreshes returning sign-in consent after a legal version change. `c59fbd46cdccf495a56e3cb2e7dc3224d9617fab` adjusts the Admin reconciliation loading state. Their exact branches and prior evidence are preserved. Exercise refreshed consent and reconciliation state against current signed builds before deciding promotion.

The worktree usage inventory found 13 GiB under Mobile and 6.4 GiB under API, including generated and shared content. The owner approved removal of only the generated `node_modules` directories from the clean Mobile `reconciliation-inbox-load-state-20261229` and `returning-legal-refresh-20261229` worktrees. Available disk space increased by 1,230,610,432 bytes. Both worktrees preserved their exact HEAD and remained Git-clean. The private cleanup receipt and inode-aware estimate identify the directories and exclude APKs, signing material, private evidence, and database volumes.
