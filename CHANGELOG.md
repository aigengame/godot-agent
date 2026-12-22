# Changelog

## [0.25.1](https://github.com/aigengame/godot-agent/compare/v0.25.0...v0.25.1) (2026-12-22)


### Bug Fixes

* **gda:** point package URLs, READMEs, and GitHub Releases to /godot-agent/ and /godot-mcp/ ([#1274](https://github.com/aigengame/godot-agent/issues/1274)) ([a032008](https://github.com/aigengame/godot-agent/commit/a03200876402b1015bd9e2c1d73d2e39f6b49507))
* **gda:** remove commas from PyPI Project-URL label and reset aborted 0.25.1 bump ([#1276](https://github.com/aigengame/godot-agent/issues/1276)) ([d5c9a88](https://github.com/aigengame/godot-agent/commit/d5c9a88a359659d1a0a3558d3f823a038be0c56d))

## [0.25.0](https://github.com/aigengame/godot-agent/compare/v0.24.2...v0.25.0) (2026-11-02)


### ⚠ BREAKING CHANGES

* **gda:** raise the support floor to Godot 4.6 ([#1258](https://github.com/aigengame/godot-agent/issues/1258))

### Features

* **gda:** disclose visible editor dialogs on stderr in the editor context ([#1257](https://github.com/aigengame/godot-agent/issues/1257)) ([#1264](https://github.com/aigengame/godot-agent/issues/1264)) ([58d63d5](https://github.com/aigengame/godot-agent/commit/58d63d518c171ddd443ebc00ec904d2d629b3119))
* **gda:** raise the support floor to Godot 4.6 ([#1258](https://github.com/aigengame/godot-agent/issues/1258)) ([648967b](https://github.com/aigengame/godot-agent/commit/648967b432a6c37eb12427dde788c736e31b775a))
* **gda:** serve project scan in the editor context ([#1259](https://github.com/aigengame/godot-agent/issues/1259)) ([2f6a0aa](https://github.com/aigengame/godot-agent/commit/2f6a0aa1416d6a6404c0b6001f2c33618dc7b5ac))
* **gda:** serve resource import in the editor context ([#1260](https://github.com/aigengame/godot-agent/issues/1260)) ([60dc0bc](https://github.com/aigengame/godot-agent/commit/60dc0bc6dcd25a1e5f8dabb8975f227a774e2578))


### Bug Fixes

* **gda:** keep a literal % in op params intact through the engine's command line ([#1261](https://github.com/aigengame/godot-agent/issues/1261)) ([#1263](https://github.com/aigengame/godot-agent/issues/1263)) ([f554008](https://github.com/aigengame/godot-agent/commit/f5540080f7815ea859062f50e179fc8895c5fa49))
* **gda:** load an empty private project for a projectless launch ([#1269](https://github.com/aigengame/godot-agent/issues/1269)) ([ec0d63c](https://github.com/aigengame/godot-agent/commit/ec0d63c9a56c3459556e5b5f6ae05d6ec43b3919))
* **gda:** name the editor scan in the unresolved main-scene remedy ([040e89a](https://github.com/aigengame/godot-agent/commit/040e89a9b84670ad3340345798bd7c552e4b815f))
* **gda:** name the import remedy in not_a_resource, and disclose what --type stores from _init ([#1272](https://github.com/aigengame/godot-agent/issues/1272)) ([0f1bd22](https://github.com/aigengame/godot-agent/commit/0f1bd228724ac4839b84fa0f0a52652fff08e91c))

## [0.24.2](https://github.com/aigengame/godot-agent/compare/v0.24.1...v0.24.2) (2026-10-28)


### Bug Fixes

* **daemon:** accept the Administrators group as the Windows runtime owner ([#1231](https://github.com/aigengame/godot-agent/issues/1231)) ([#1232](https://github.com/aigengame/godot-agent/issues/1232)) ([d5c6033](https://github.com/aigengame/godot-agent/commit/d5c603340cf2fe265954b06aa590f732a615d962))
* **daemon:** create the Windows engine inside its Job ([#1229](https://github.com/aigengame/godot-agent/issues/1229)) ([#1243](https://github.com/aigengame/godot-agent/issues/1243)) ([898a0bd](https://github.com/aigengame/godot-agent/commit/898a0bd0baf0d0c28598b4f729786833dc8e6295))
* **daemon:** wait out a denied read of the Windows endpoint record ([#1229](https://github.com/aigengame/godot-agent/issues/1229)) ([#1245](https://github.com/aigengame/godot-agent/issues/1245)) ([e4d63fd](https://github.com/aigengame/godot-agent/commit/e4d63fd67b1797410479e221113cce16d2415649))
* **daemon:** wait out a transient hold on the Windows endpoint record ([#1236](https://github.com/aigengame/godot-agent/issues/1236)) ([#1241](https://github.com/aigengame/godot-agent/issues/1241)) ([abc082b](https://github.com/aigengame/godot-agent/commit/abc082bad4e644eb581f688b9ccb639a6abcb219))

## [0.24.1](https://github.com/aigengame/godot-agent/compare/v0.24.0...v0.24.1) (2026-10-15)


### Bug Fixes

* **daemon:** give a structured result for an unreadable Unix pidfile ([#1201](https://github.com/aigengame/godot-agent/issues/1201)) ([#1208](https://github.com/aigengame/godot-agent/issues/1208)) ([c9deaa5](https://github.com/aigengame/godot-agent/commit/c9deaa5994a38d81f43ed0b2300ab5ae92898c3a))
* **daemon:** refuse a host the published Live platform set does not list ([#1197](https://github.com/aigengame/godot-agent/issues/1197)) ([036a635](https://github.com/aigengame/godot-agent/commit/036a635fd3bb32ff755b94e928c63883f488e12d))
* **harness:** preserve bundled script bytes during materialization ([#1188](https://github.com/aigengame/godot-agent/issues/1188)) ([08de860](https://github.com/aigengame/godot-agent/commit/08de860aef9bf9c3512a614a6d0470e57aa684aa))
* **ops:** type the payload's enum parameters int ([#1205](https://github.com/aigengame/godot-agent/issues/1205)) ([#1207](https://github.com/aigengame/godot-agent/issues/1207)) ([da1fe5f](https://github.com/aigengame/godot-agent/commit/da1fe5f4f2a5ea6c424a9d6c5dda76440df7531f))

## [0.24.0](https://github.com/aigengame/godot-agent/compare/v0.23.0...v0.24.0) (2026-10-11)


### Features

* **daemon:** allow inert harness lifecycle on Windows ([#1142](https://github.com/aigengame/godot-agent/issues/1142)) ([a3c73c1](https://github.com/aigengame/godot-agent/commit/a3c73c12a8dd3afd52d89ccb9facae75f794faed))
* **daemon:** support authenticated Windows lifecycle ([#1144](https://github.com/aigengame/godot-agent/issues/1144)) ([82821b3](https://github.com/aigengame/godot-agent/commit/82821b36caecc3df5b34a3a32d8b2d3298ce7d0f))
* **daemon:** support owned Windows headless Live sessions ([#1145](https://github.com/aigengame/godot-agent/issues/1145)) ([ba35033](https://github.com/aigengame/godot-agent/commit/ba35033c12c29b100634fd2903ef60820f570c0e))
* **game:** support Windows headless state operations ([#1146](https://github.com/aigengame/godot-agent/issues/1146)) ([e17d70d](https://github.com/aigengame/godot-agent/commit/e17d70d26593d9101042cacb237e71e88f9ffdc4))
* **input:** support Windows headless input routes ([#1147](https://github.com/aigengame/godot-agent/issues/1147)) ([afba6c6](https://github.com/aigengame/godot-agent/commit/afba6c6daf9fd4aa2503177e7cfaefcb4e58b14d))
* **observations:** support Windows headless monitoring and logs ([#1148](https://github.com/aigengame/godot-agent/issues/1148)) ([7f80bb0](https://github.com/aigengame/godot-agent/commit/7f80bb04e1e2abd76876e54ec4d0984fd12fbdf0))
* **screen:** support Windows windowed capture and frame receipts ([#1149](https://github.com/aigengame/godot-agent/issues/1149)) ([92fdc40](https://github.com/aigengame/godot-agent/commit/92fdc403f2fd35505d4a7f66e9c1566ea286a78b))
* **windows:** promote accumulated platform capabilities to main ([cb259f5](https://github.com/aigengame/godot-agent/commit/cb259f5e0eb2b95a37b7449699fdd050bccd348b))


### Bug Fixes

* **daemon:** report Windows lifecycle failures by their recovery ([#1162](https://github.com/aigengame/godot-agent/issues/1162)) ([#1168](https://github.com/aigengame/godot-agent/issues/1168)) ([ac6fdad](https://github.com/aigengame/godot-agent/commit/ac6fdadb2fb4ccda9f9618f30352cd11cb3b01dd))
* **mcp:** preserve native Windows command argv ([#1143](https://github.com/aigengame/godot-agent/issues/1143)) ([41d8fc5](https://github.com/aigengame/godot-agent/commit/41d8fc543aa40e77ace1bc6384f7209b83f53e16))
* **mcp:** route native Windows file roots to the intended project ([#1133](https://github.com/aigengame/godot-agent/issues/1133)) ([2740b23](https://github.com/aigengame/godot-agent/commit/2740b239a6cf445dc57a588cad2aac119e22cffa))
* **payload:** prevent static script cleanup trigger ([#1167](https://github.com/aigengame/godot-agent/issues/1167)) ([aa69aa3](https://github.com/aigengame/godot-agent/commit/aa69aa3f959a5d47301d689447eb0e98a19216cd))
* **project:** classify denied Windows directory creation correctly ([#1138](https://github.com/aigengame/godot-agent/issues/1138)) ([70f3db6](https://github.com/aigengame/godot-agent/commit/70f3db6537b8458a8920a7b4f2ba6310d1403947))
* **runtime:** classify known Windows native exception exits ([#1141](https://github.com/aigengame/godot-agent/issues/1141)) ([62dde04](https://github.com/aigengame/godot-agent/commit/62dde04cf3685e86834563a4fee650d92c7f6ae9))

## [0.23.0](https://github.com/aigengame/godot-agent/compare/v0.22.0...v0.23.0) (2026-10-07)


### ⚠ BREAKING CHANGES

* **gda:** remove the built-in Godot path; add an agent TL;DR to the READMEs ([#1132](https://github.com/aigengame/godot-agent/issues/1132))

### Features

* **skill:** install the gda skill with the Skills CLI ([#1127](https://github.com/aigengame/godot-agent/issues/1127)) ([675f1fa](https://github.com/aigengame/godot-agent/commit/675f1faf037635958d43efccfb21658e6fcdc293))


### Bug Fixes

* **gda:** remove the built-in Godot path; add an agent TL;DR to the READMEs ([#1132](https://github.com/aigengame/godot-agent/issues/1132)) ([02e78a6](https://github.com/aigengame/godot-agent/commit/02e78a62701c36e98d23bb4610b7e3eb4c1bc904))

## [0.22.0](https://github.com/aigengame/godot-agent/compare/v0.21.0...v0.22.0) (2026-10-04)


### Features

* **gda:** resource-based components — class index scan, class_name-typed assignment, local-to-scene read-back, skill guidance ([e1c49b9](https://github.com/aigengame/godot-agent/commit/e1c49b93d27100219881f79d1923e7e5026a88e2))
* **node:** assign a Resource to a script class_name-typed export ([#1083](https://github.com/aigengame/godot-agent/issues/1083)) ([2621bae](https://github.com/aigengame/godot-agent/commit/2621bae531620e104fa5dc3e240bacb8a59daadb))
* **project:** add project scan to own the engine class index ([#1078](https://github.com/aigengame/godot-agent/issues/1078)) ([59c97fd](https://github.com/aigengame/godot-agent/commit/59c97fdae085bf33ea2dfe90f34a42255df7403d))


### Bug Fixes

* **gda:** read a local-to-scene resource back as its stored reference ([#1080](https://github.com/aigengame/godot-agent/issues/1080)) ([d1afbc9](https://github.com/aigengame/godot-agent/commit/d1afbc98823a86b5e0badbf37b6344a143793684))
* **resource:** resource import follows the child-stderr rule through one shared import-pass step ([#1087](https://github.com/aigengame/godot-agent/issues/1087)) ([94ea467](https://github.com/aigengame/godot-agent/commit/94ea46719d7b27ab771872c81f600db7e941e28e))

## [0.21.0](https://github.com/aigengame/godot-agent/compare/v0.20.0...v0.21.0) (2026-10-02)


### Features

* **scene:** add scene create --inherits for an inherited scene ([#1059](https://github.com/aigengame/godot-agent/issues/1059)) ([339477d](https://github.com/aigengame/godot-agent/commit/339477de3292dbd86baab78b811826e9b88117ed))
* **scene:** scene inheritance — create inherited scenes, edit them by the editor's rules, read them composed ([2ff6d0b](https://github.com/aigengame/godot-agent/commit/2ff6d0b4f65da5572d1016ef5bfc3294e50e4c35))


### Bug Fixes

* **gda:** scene delete root_type, node add --instance echo, and --index disclosure under an instanced child ([#1056](https://github.com/aigengame/godot-agent/issues/1056)) ([99c41a7](https://github.com/aigengame/godot-agent/commit/99c41a73d7ee8bd4cc61c2d5de1c229231614d3e))
* **node:** refuse disconnect-signal of a foreign connection ([#1060](https://github.com/aigengame/godot-agent/issues/1060)) ([2e2f091](https://github.com/aigengame/godot-agent/commit/2e2f09118f574916d8e7eaaf087cc9422c2aab24))
* **node:** refuse remove and move of a foreign node ([#1057](https://github.com/aigengame/godot-agent/issues/1057)) ([48fe7da](https://github.com/aigengame/godot-agent/commit/48fe7da1fc6403529eb5f609adbb4bd3ea78bb88))
* **node:** refuse writes inside a non-editable instanced child ([#1062](https://github.com/aigengame/godot-agent/issues/1062)) ([3ae3bb7](https://github.com/aigengame/godot-agent/commit/3ae3bb7977dbacad8a7104fa174d8e7dd23b2e98))
* **scene:** compose the base chain in scene get and node list ([#1061](https://github.com/aigengame/godot-agent/issues/1061)) ([2660e9f](https://github.com/aigengame/godot-agent/commit/2660e9fb3db559d1f31d7a1e0fc4e750bebd022f))

## [0.20.0](https://github.com/aigengame/godot-agent/compare/v0.19.0...v0.20.0) (2026-09-28)


### Features

* **gda:** add project create for a minimal project at a destination ([#1038](https://github.com/aigengame/godot-agent/issues/1038)) ([cf2f8b9](https://github.com/aigengame/godot-agent/commit/cf2f8b95965723eab2975e7fa1712c1b2bb72bff))
* **gda:** architecture refactor W4 — project create, a projectless launch that ignores the working directory, and skill guidance ([79b8fb0](https://github.com/aigengame/godot-agent/commit/79b8fb05da333eb65e0a14d374b3385cc1ac0ad6))


### Bug Fixes

* **gda:** architecture refactor W1 — one dispatch entry, one live exchange, and structured refusals for an empty --godot and a targetless skill install ([830b064](https://github.com/aigengame/godot-agent/commit/830b064a8d61d3967a58d5fb2edcae0c22369931))
* **gda:** keep a command that inherits no project from booting the cwd project ([#1037](https://github.com/aigengame/godot-agent/issues/1037)) ([fe51fe1](https://github.com/aigengame/godot-agent/commit/fe51fe134977e1908639553fdc1570f861acca71))
* **gda:** refuse a skill install with no target and dispatch through one entry ([#1020](https://github.com/aigengame/godot-agent/issues/1020)) ([1631b7d](https://github.com/aigengame/godot-agent/commit/1631b7dfd229a3d93d4f0377c9f3688da3ddfa0e))
* **gda:** refuse an empty --godot with binary_not_found on every caller ([#1018](https://github.com/aigengame/godot-agent/issues/1018)) ([ac4e8d5](https://github.com/aigengame/godot-agent/commit/ac4e8d5b489004926df04c650c1a023c4835ad0f))
* **gda:** run screen and perf through the shared live exchange ([#1019](https://github.com/aigengame/godot-agent/issues/1019)) ([d1c566f](https://github.com/aigengame/godot-agent/commit/d1c566f8e41946be55881f2e896d5cecb0552206))

## [0.19.0](https://github.com/aigengame/godot-agent/compare/v0.18.0...v0.19.0) (2026-09-22)


### Features

* **gda:** dogfooding II W5 — export smoke and one project tree inventory ([27c04d7](https://github.com/aigengame/godot-agent/commit/27c04d76969b06733e80c4d27895aa7fd982d66f))
* **gda:** dogfooding II W6 — literal ~user paths and resource import's skipped count ([63b4f96](https://github.com/aigengame/godot-agent/commit/63b4f96cc9b1fc236fa2d6f3bfa6a46de1a5fd19))
* **gda:** export smoke runs a caller-selected export artifact headlessly and reports its completed process evidence ([#979](https://github.com/aigengame/godot-agent/issues/979)) ([d715d50](https://github.com/aigengame/godot-agent/commit/d715d50f9ec38bcd26725b94815ca1722188959f))
* **gda:** resource import reports the entries its inventory could not see, and one unlistable inode counts once ([#990](https://github.com/aigengame/godot-agent/issues/990)) ([d272762](https://github.com/aigengame/godot-agent/commit/d272762058bc1a36d52ab68cab2db88267dfe63c))


### Bug Fixes

* **gda:** dogfooding II W7 — a filesystem-only export destination and launch tests that cannot expire before the spawn ([761828f](https://github.com/aigengame/godot-agent/commit/761828f669db9e1bd315198e1933f96a570a0478))
* **gda:** export run takes a filesystem destination only and publishes its absolute artifact path ([#1003](https://github.com/aigengame/godot-agent/issues/1003)) ([91f350f](https://github.com/aigengame/godot-agent/commit/91f350fb6a7384051e59382504a9e48b0c13462b))
* **gda:** path options take an unresolvable ~user as a literal name, not a traceback ([#988](https://github.com/aigengame/godot-agent/issues/988)) ([a5e21bf](https://github.com/aigengame/godot-agent/commit/a5e21bf553f106452419dee5d2da8eefd0c4e3dd))

## [0.18.0](https://github.com/aigengame/godot-agent/compare/v0.17.0...v0.18.0) (2026-09-16)


### Features

* **gda:** dogfooding II W4 — project-tree mutation report, failure-envelope placement, script-error policy table, render frame and settle ([0a749f1](https://github.com/aigengame/godot-agent/commit/0a749f11673a1f2681169a5a82b90abafc23bac0))
* **gda:** screen capture names its render frame and settles frames ([#847](https://github.com/aigengame/godot-agent/issues/847)) ([29f8f5b](https://github.com/aigengame/godot-agent/commit/29f8f5b96fb445d908df53b4b0b2215cac41c4f1))
* **gda:** script run failure envelopes carry the user-data placement ([#862](https://github.com/aigengame/godot-agent/issues/862)) ([8a99e64](https://github.com/aigengame/godot-agent/commit/8a99e64d9ae2051b651c351b106691c3454a8fca))


### Bug Fixes

* **gda:** export run reports the project-tree mutations of the native export ([#839](https://github.com/aigengame/godot-agent/issues/839)) ([a9e9044](https://github.com/aigengame/godot-agent/commit/a9e9044a615bb9545a1e3a9509541e9261804ffa))

## [0.17.0](https://github.com/aigengame/godot-agent/compare/v0.16.0...v0.17.0) (2026-09-14)


### Features

* **gda:** daemon readiness reports the session's startup script errors ([#848](https://github.com/aigengame/godot-agent/issues/848)) ([85ff64f](https://github.com/aigengame/godot-agent/commit/85ff64f62a5d3bb3507a357234e93d160bb8bbd2))
* **gda:** dogfooding II W3 — game tree depth, import reasons, project_file boundaries, readiness verdict, shutdown leaks, case mismatch, game rect sizes, perf summary ([ce10dfd](https://github.com/aigengame/godot-agent/commit/ce10dfd04797d9f06d5ba3375ece61b68a33474f))
* **gda:** game rect reports the minimum sizes and the local rect ([#852](https://github.com/aigengame/godot-agent/issues/852)) ([ce398cc](https://github.com/aigengame/godot-agent/commit/ce398cc5e21f9f1b690df7853eecef96c5c72181))
* **gda:** perf monitors --summary omits the rows, and a window reports what it retained ([#846](https://github.com/aigengame/godot-agent/issues/846)) ([2858630](https://github.com/aigengame/godot-agent/commit/2858630c562b89eb743b539a5936a170d65fdd7d))
* **gda:** resource import says why an asset is invalid or failed ([#853](https://github.com/aigengame/godot-agent/issues/853)) ([d774f1b](https://github.com/aigengame/godot-agent/commit/d774f1bedcb73662157c910a2927571a610f3bc1))
* **gda:** script run --strict fails a run the engine reports leaking at exit ([#844](https://github.com/aigengame/godot-agent/issues/844)) ([d0f30ce](https://github.com/aigengame/godot-agent/commit/d0f30cefd530a6998ba684cec796533f2008420f))


### Bug Fixes

* **gda:** a case-mismatched res:// path is a typed refusal ([#845](https://github.com/aigengame/godot-agent/issues/845)) ([d0886b9](https://github.com/aigengame/godot-agent/commit/d0886b9a27c8f2642cad475afb6be231983c39ce))
* **gda:** game tree serializes every tree its result model accepts ([#929](https://github.com/aigengame/godot-agent/issues/929)) ([fe39fd8](https://github.com/aigengame/godot-agent/commit/fe39fd8e7bff2845e4d69208fff2ee23c0ad9753))

## [0.16.0](https://github.com/aigengame/godot-agent/compare/v0.15.0...v0.16.0) (2026-09-08)


### Features

* **gda:** dogfooding II W2 — import evidence core, template roots, bounded project writes, action --as-event, game find ([b7c4856](https://github.com/aigengame/godot-agent/commit/b7c48569377e9796088137a61bb89f1ade39f9c9))
* **gda:** game find locates runtime nodes by name, type or unique name ([#855](https://github.com/aigengame/godot-agent/issues/855)) ([a2313fd](https://github.com/aigengame/godot-agent/commit/a2313fd08baf3649dd9c83431e269b1d8d0e1205))
* **gda:** input action --as-event delivers an InputEventAction through the viewport ([#854](https://github.com/aigengame/godot-agent/issues/854)) ([7673f08](https://github.com/aigengame/godot-agent/commit/7673f0872269a04c734084d5127e1dd9633c5a5c))


### Bug Fixes

* **gda:** bound a project write to the request and report the file it reserialized ([#843](https://github.com/aigengame/godot-agent/issues/843)) ([7f1ad18](https://github.com/aigengame/godot-agent/commit/7f1ad18faac0f5d876ea7e7b5401a56458437ab8))
* **gda:** export names both template directories when --user-data-root hides the host's ([#840](https://github.com/aigengame/godot-agent/issues/840)) ([fd1f4d5](https://github.com/aigengame/godot-agent/commit/fd1f4d5277cc09b944efa7150fb0bfa2ce0950ff))

## [0.15.0](https://github.com/aigengame/godot-agent/compare/v0.14.0...v0.15.0) (2026-09-07)


### Features

* **gda:** bound `game tree` with --root and --max-depth ([#849](https://github.com/aigengame/godot-agent/issues/849)) ([#858](https://github.com/aigengame/godot-agent/issues/858)) ([56a8aff](https://github.com/aigengame/godot-agent/commit/56a8aff258a456260a88c6865db6a39a97490829))
* **gda:** curate the script --path and --strict near misses ([#851](https://github.com/aigengame/godot-agent/issues/851)) ([#857](https://github.com/aigengame/godot-agent/issues/857)) ([6481678](https://github.com/aigengame/godot-agent/commit/64816785311a95df11760d355d9f04b3f1f04b69))
* **gda:** dogfooding II W1 — script near misses, user-data disclosure, joypad bindings, injection route, bounded game tree ([cfcb865](https://github.com/aigengame/godot-agent/commit/cfcb8658e67df418a69694840a37a22a9cd3cbe0))
* **gda:** input results name the injection route they used ([#838](https://github.com/aigengame/godot-agent/issues/838)) ([#861](https://github.com/aigengame/godot-agent/issues/861)) ([0dd447b](https://github.com/aigengame/godot-agent/commit/0dd447b511f478cbbbaccab4d25a0797b5fcfdfd))
* **gda:** project add-input-action binds joypad buttons and axis directions ([#842](https://github.com/aigengame/godot-agent/issues/842)) ([#859](https://github.com/aigengame/godot-agent/issues/859)) ([e997cd7](https://github.com/aigengame/godot-agent/commit/e997cd7ba204c4af24ae688989478a4c03a4029a))
* **gda:** script run reports the launch's user-data placement, and both helps cross-reference --user-data-root ([#850](https://github.com/aigengame/godot-agent/issues/850)) ([#860](https://github.com/aigengame/godot-agent/issues/860)) ([36b96bc](https://github.com/aigengame/godot-agent/commit/36b96bc237cdf5bc20672c43cab3d318e11c2e14))

## [0.14.0](https://github.com/aigengame/godot-agent/compare/v0.13.0...v0.14.0) (2026-09-05)


### Features

* **gda:** align package metadata with product positioning ([#835](https://github.com/aigengame/godot-agent/issues/835)) ([6fb6129](https://github.com/aigengame/godot-agent/commit/6fb6129642a9b9ef65f8634cdca8caeebc466bd1))
* **gda:** daemon start refuses a project with no main scene before the engine can pop a native alert ([#829](https://github.com/aigengame/godot-agent/issues/829)) ([#831](https://github.com/aigengame/godot-agent/issues/831)) ([fb649f3](https://github.com/aigengame/godot-agent/commit/fb649f33c0b7f5e173406644046e415d1ab788d7))

## [0.13.0](https://github.com/aigengame/godot-agent/compare/v0.12.0...v0.13.0) (2026-09-03)


### Features

* **gda:** accept --json on every command group ([#683](https://github.com/aigengame/godot-agent/issues/683)) ([#779](https://github.com/aigengame/godot-agent/issues/779)) ([59efe13](https://github.com/aigengame/godot-agent/commit/59efe13c54bd1118a821aa87e2d96b310148d655))
* **gda:** compose scene validate over instanced sub-scenes ([#721](https://github.com/aigengame/godot-agent/issues/721)) ([#769](https://github.com/aigengame/godot-agent/issues/769)) ([a24ba13](https://github.com/aigengame/godot-agent/commit/a24ba137697b898928f890efba9dafaf6d1bd51b))
* **gda:** dogfooding P2 — push_error diagnostics, composed scene validate, sandbox envelope, res:// containment, live float transport ([9122e03](https://github.com/aigengame/godot-agent/commit/9122e03ef91fcd4c974b649db33a4948193e7b2b))
* **gda:** dogfooding P3 — group --json, timeout capture, one traversal, graph identity, headless float precision, budget refusal ([181da20](https://github.com/aigengame/godot-agent/commit/181da20d2ea418977600bd73d2958dc4308e8de6))
* **gda:** dogfooding P4 — typed failure evidence, human rendering, one containment answer, float refusal, one scene-text reader, symlink identity, preflight timing, one group walk ([6413671](https://github.com/aigengame/godot-agent/commit/64136719c6a615ab94887aeeb3447f895511744e))
* **gda:** dogfooding W5 — containment gate, emission-seam stderr rule, engine-aligned walk, container float refusal ([9dd5aa9](https://github.com/aigengame/godot-agent/commit/9dd5aa9ba9dbf59f9dde8e4a18c5756587257514))
* **gda:** human-mode failure rendering as real lines ([#685](https://github.com/aigengame/godot-agent/issues/685)) ([#798](https://github.com/aigengame/godot-agent/issues/798)) ([ac0b2cf](https://github.com/aigengame/godot-agent/commit/ac0b2cf3509d2bfb53dbdc1e4ee0042ec3f2c376))
* **gda:** one containment answer, and refuse a target another project owns ([#763](https://github.com/aigengame/godot-agent/issues/763), [#697](https://github.com/aigengame/godot-agent/issues/697)) ([#799](https://github.com/aigengame/godot-agent/issues/799)) ([1345b91](https://github.com/aigengame/godot-agent/commit/1345b91a13ccdaedccbe7ab057aef1bc633b8f0e))
* **gda:** recognize a project-raised push_error as a script diagnostic ([#722](https://github.com/aigengame/godot-agent/issues/722)) ([#767](https://github.com/aigengame/godot-agent/issues/767)) ([b40893a](https://github.com/aigengame/godot-agent/commit/b40893ae77dad53457d1120af407134d794cf27c))
* **gda:** report the elapsed clock and reached ceiling on a preflight timeout ([#787](https://github.com/aigengame/godot-agent/issues/787)) ([#791](https://github.com/aigengame/godot-agent/issues/791)) ([195ff47](https://github.com/aigengame/godot-agent/commit/195ff4750f6176aada2a133d0af262d4a0f3a9cf))
* **gda:** typed evidence on the shared failure envelope ([#687](https://github.com/aigengame/godot-agent/issues/687)) ([#796](https://github.com/aigengame/godot-agent/issues/796)) ([3cc83b0](https://github.com/aigengame/godot-agent/commit/3cc83b09d7bd69db0a4de16b158bfd8030ac738b))


### Bug Fixes

* **gda:** caller-first timeout remediation, with the decisions recorded ([#716](https://github.com/aigengame/godot-agent/issues/716), [#717](https://github.com/aigengame/godot-agent/issues/717), [#684](https://github.com/aigengame/godot-agent/issues/684)) ([#793](https://github.com/aigengame/godot-agent/issues/793)) ([215c12a](https://github.com/aigengame/godot-agent/commit/215c12ac599153112d0261bacbd393a3973ce963))
* **gda:** close the res://../ containment bypass in path_outside_project ([#766](https://github.com/aigengame/godot-agent/issues/766)) ([8a06aeb](https://github.com/aigengame/godot-agent/commit/8a06aeb69005053a79d064f8537c3830445d16c9))
* **gda:** decide the live float transport policy in both directions ([#770](https://github.com/aigengame/godot-agent/issues/770)) ([a872560](https://github.com/aigengame/godot-agent/commit/a872560302e65ccf4c4785e293fbcbad1408cd02))
* **gda:** decide the res:// walk's symlink policy by filesystem identity ([#760](https://github.com/aigengame/godot-agent/issues/760)) ([#795](https://github.com/aigengame/godot-agent/issues/795)) ([a1f9b6d](https://github.com/aigengame/godot-agent/commit/a1f9b6daec04244b7b1fabaf60b620f255df642b))
* **gda:** dogfooding phase-2 P1 — parser, walk, and input-authority fixes (dev→main promotion) ([b616e7f](https://github.com/aigengame/godot-agent/commit/b616e7fbaf782a44df4a1b24614d7ad02a7446f2))
* **gda:** one canonical identity for the project reference graph ([#774](https://github.com/aigengame/godot-agent/issues/774)) ([#777](https://github.com/aigengame/godot-agent/issues/777)) ([cd9ad81](https://github.com/aigengame/godot-agent/commit/cd9ad816810e2b531c2573044346b123f804b407))
* **gda:** one reader for scene text, correcting four substring-read misattributions ([#775](https://github.com/aigengame/godot-agent/issues/775)) ([#794](https://github.com/aigengame/godot-agent/issues/794)) ([a40c92c](https://github.com/aigengame/godot-agent/commit/a40c92c5cb9c79a90745b6f79514d049fa9431ad))
* **gda:** one root-cache exclusion for every res:// walk ([#712](https://github.com/aigengame/godot-agent/issues/712)) ([#758](https://github.com/aigengame/godot-agent/issues/758)) ([8d445e6](https://github.com/aigengame/godot-agent/commit/8d445e6336dfe76692c3a13f4b17bce447637d60))
* **gda:** one traversal for the four res:// walkers ([#764](https://github.com/aigengame/godot-agent/issues/764)) ([#778](https://github.com/aigengame/godot-agent/issues/778)) ([d337a0d](https://github.com/aigengame/godot-agent/commit/d337a0d48aad7168db803fd7343e3e8d6dae0792))
* **gda:** preserve the captured output of every timed-out launch ([#714](https://github.com/aigengame/godot-agent/issues/714)) ([#781](https://github.com/aigengame/godot-agent/issues/781)) ([1ba7490](https://github.com/aigengame/godot-agent/commit/1ba749060f0b06aff1f07221f1f6138f5ce702ff))
* **gda:** refuse a --value literal Godot's float parser destroys ([#772](https://github.com/aigengame/godot-agent/issues/772)) ([#797](https://github.com/aigengame/godot-agent/issues/797)) ([c1e5aee](https://github.com/aigengame/godot-agent/commit/c1e5aee36f5815b44c6c870308f784763349e1ef))
* **gda:** refuse a container float the parser destroys, on the raw text ([#805](https://github.com/aigengame/godot-agent/issues/805)) ([#809](https://github.com/aigengame/godot-agent/issues/809)) ([d2430c6](https://github.com/aigengame/godot-agent/commit/d2430c65fe2677e6e297b3f2b5ac4ad12be4019b))
* **gda:** report headless float reads at full binary64 precision ([#771](https://github.com/aigengame/godot-agent/issues/771)) ([#780](https://github.com/aigengame/godot-agent/issues/780)) ([873f0c6](https://github.com/aigengame/godot-agent/commit/873f0c66e3368934b130fd7e29c6645552942564))
* **gda:** route an invalid budget entry through the shared refusal renderer ([#759](https://github.com/aigengame/godot-agent/issues/759)) ([#776](https://github.com/aigengame/godot-agent/issues/776)) ([f91af58](https://github.com/aigengame/godot-agent/commit/f91af58e55bb3cc22e3a4f6c220c67c72b34e887))
* **gda:** script validate help names the code the refusal emits ([#811](https://github.com/aigengame/godot-agent/issues/811)) ([#812](https://github.com/aigengame/godot-agent/issues/812)) ([16c32d9](https://github.com/aigengame/godot-agent/commit/16c32d96758f72370d73610f9144f8470007afb9))
* **gda:** stop the script-error parser eating a genuine trailing dot ([#756](https://github.com/aigengame/godot-agent/issues/756)) ([78d17f1](https://github.com/aigengame/godot-agent/commit/78d17f19a52d5c9b1f667dabeb444c5b9a348f38))
* **gda:** structured envelope for a filesystem-restricted harness install ([#768](https://github.com/aigengame/godot-agent/issues/768)) ([6a132a4](https://github.com/aigengame/godot-agent/commit/6a132a41cb6906b76c868cdeb8018a3d167af6d8))
* **gda:** the emission seam's stderr rule reaches the preflight recipe ([#803](https://github.com/aigengame/godot-agent/issues/803)) ([#806](https://github.com/aigengame/godot-agent/issues/806)) ([f7dfeea](https://github.com/aigengame/godot-agent/commit/f7dfeea4178960b0ed34387b227a3ef5ba38aa02))
* **gda:** the res:// walk skips nested projects and .gdignore directories, as the engine does ([#804](https://github.com/aigengame/godot-agent/issues/804)) ([#808](https://github.com/aigengame/godot-agent/issues/808)) ([05be049](https://github.com/aigengame/godot-agent/commit/05be049559c181892bbe8cdef3478e96925ae453))

## [0.12.0](https://github.com/aigengame/godot-agent/compare/v0.11.0...v0.12.0) (2026-08-27)


### Features

* **gda:** bounded result payloads — frames summary envelope and script-run stdout cap ([#665](https://github.com/aigengame/godot-agent/issues/665)) ([#748](https://github.com/aigengame/godot-agent/issues/748)) ([878b6da](https://github.com/aigengame/godot-agent/commit/878b6da4ead780937e7094ac4d5f6408c266ee0b))
* **gda:** capture receipt binds session, scene, state, and output hash ([#660](https://github.com/aigengame/godot-agent/issues/660)) ([#746](https://github.com/aigengame/godot-agent/issues/746)) ([d186a66](https://github.com/aigengame/godot-agent/commit/d186a66c2e97a0645e87cd1609ddf612a8e6d6e7))
* **gda:** declared read-only game call surface ([#673](https://github.com/aigengame/godot-agent/issues/673)) ([#749](https://github.com/aigengame/godot-agent/issues/749)) ([d66decb](https://github.com/aigengame/godot-agent/commit/d66decb69aeccb27dd6213ab12b9334f73840064))
* **gda:** dogfooding wave 5 — live capture closure (dev→main promotion) ([9509403](https://github.com/aigengame/godot-agent/commit/950940369ed7cc70a5716a5bd6fdbe44a93490cd))
* **gda:** predicate-gated screen capture with atomic input events ([#661](https://github.com/aigengame/godot-agent/issues/661)) ([#743](https://github.com/aigengame/godot-agent/issues/743)) ([4a2fb0c](https://github.com/aigengame/godot-agent/commit/4a2fb0cbdadee965af4685df19b9793c66c4281a))

## [0.11.0](https://github.com/aigengame/godot-agent/compare/v0.10.0...v0.11.0) (2026-08-25)


### Features

* **gda:** complete activation gestures and guard the viewport-enter notify ([#647](https://github.com/aigengame/godot-agent/issues/647), [#652](https://github.com/aigengame/godot-agent/issues/652)) ([#732](https://github.com/aigengame/godot-agent/issues/732)) ([03e4720](https://github.com/aigengame/godot-agent/commit/03e472085c03955245b5157be447fb4d1143fedf))
* **gda:** dogfooding wave 4 — harness/daemon wave (dev→main promotion) ([85d8a28](https://github.com/aigengame/godot-agent/commit/85d8a285eacd2b7523f01216b6eca868cab59933))
* **gda:** perf sample — bounded engine-monitor windows with statistics and budget verdicts ([#662](https://github.com/aigengame/godot-agent/issues/662)) ([#735](https://github.com/aigengame/godot-agent/issues/735)) ([977ae71](https://github.com/aigengame/godot-agent/commit/977ae71c25f3dfd705a467af90ff09a7d4c7bfd0))
* **gda:** resource import — scoped import surface for clean-worktree loading ([#668](https://github.com/aigengame/godot-agent/issues/668)) ([#738](https://github.com/aigengame/godot-agent/issues/738)) ([f430e27](https://github.com/aigengame/godot-agent/commit/f430e2777ac0d8cb34826d8d5a720f9d767c9553))
* **gda:** texture projection — inspectable identity for path-less resource values ([#666](https://github.com/aigengame/godot-agent/issues/666)) ([#736](https://github.com/aigengame/godot-agent/issues/736)) ([c7f6e4c](https://github.com/aigengame/godot-agent/commit/c7f6e4c01e25e53b05953c80b72966adc3e504f8))

## [0.10.0](https://github.com/aigengame/godot-agent/compare/v0.9.0...v0.10.0) (2026-08-21)


### ⚠ BREAKING CHANGES

* **gda:** argv-binding metadata in the emitted schemas and a discriminated input-event union ([#719](https://github.com/aigengame/godot-agent/issues/719))
* **gda:** the script validate result moved its per-script fields into a scripts array — {valid, scripts:[{path, valid, error_string, diagnostics}], project_root}; the former top-level path/error_string/diagnostics keys are gone. valid and project_root keep their names and meanings.

### Features

* **gda:** accept --json on the root and schema discovery surfaces ([#677](https://github.com/aigengame/godot-agent/issues/677)) ([ddd423c](https://github.com/aigengame/godot-agent/commit/ddd423c85cf90890779461a29ed09792297b1136))
* **gda:** accept both script-path forms for script run (ADR-0031 amendment) ([#693](https://github.com/aigengame/godot-agent/issues/693)) ([b291085](https://github.com/aigengame/godot-agent/commit/b2910854dbc91f7400ab9d07cc3de5160c573c95))
* **gda:** argv-binding metadata in the emitted schemas and a discriminated input-event union ([#719](https://github.com/aigengame/godot-agent/issues/719)) ([918dba1](https://github.com/aigengame/godot-agent/commit/918dba1feba615ee5f0b6affd32fce7b38402a90))
* **gda:** configurable script-run timeout that preserves captured output and fails fast on aborted scripts ([#655](https://github.com/aigengame/godot-agent/issues/655)) ([#705](https://github.com/aigengame/godot-agent/issues/705)) ([40b4c06](https://github.com/aigengame/godot-agent/commit/40b4c06de656f57f6ea03632744959cbd4b5814f))
* **gda:** report structured install provenance from --version --json ([#692](https://github.com/aigengame/godot-agent/issues/692)) ([1c15c25](https://github.com/aigengame/godot-agent/commit/1c15c257f378a9e850c5105f9d15e4d5bf10deb7))
* **gda:** static scene validation and a bounded startup preflight ([#664](https://github.com/aigengame/godot-agent/issues/664)) ([#720](https://github.com/aigengame/godot-agent/issues/720)) ([3bc7a7b](https://github.com/aigengame/godot-agent/commit/3bc7a7b0a101d85b490d966108aca51fdf346b12))
* **gda:** structured near-miss hints, the version/help/daemon-install commands, and info --project ([#718](https://github.com/aigengame/godot-agent/issues/718)) ([8cec419](https://github.com/aigengame/godot-agent/commit/8cec419600d415e10b0d9882ca236a201c25682a))
* **gda:** validate a batch of scripts in one engine launch ([#663](https://github.com/aigengame/godot-agent/issues/663)) ([#710](https://github.com/aigengame/godot-agent/issues/710)) ([660725e](https://github.com/aigengame/godot-agent/commit/660725e1aebdbc8c8b2b9430560893ff75932a6b))


### Bug Fixes

* **gda:** close the PR [#709](https://github.com/aigengame/godot-agent/issues/709) review's code findings ([8912c0f](https://github.com/aigengame/godot-agent/commit/8912c0fc6bb405802b0d0bb6d7d9630d7226c1b2))
* **gda:** keep the harness serving live operations while the SceneTree is paused ([#681](https://github.com/aigengame/godot-agent/issues/681)) ([910cf47](https://github.com/aigengame/godot-agent/commit/910cf4747db88930fe8e158fe19d172f375db42a))
* **gda:** make gda the verdict authority for script run (ADR-0031 amendment) ([#678](https://github.com/aigengame/godot-agent/issues/678)) ([37dfa70](https://github.com/aigengame/godot-agent/commit/37dfa7093fb65e40e1a80471f6e9f0c449766678))
* **gda:** preflight and redirect the Godot user-data root for the headless launch ([#696](https://github.com/aigengame/godot-agent/issues/696)) ([9fb05e9](https://github.com/aigengame/godot-agent/commit/9fb05e9edab4eab361b417e4a1f03054bf67b1ba))
* **gda:** refuse a script validate outside the resolved project and report the root ([#695](https://github.com/aigengame/godot-agent/issues/695)) ([ca8d5dd](https://github.com/aigengame/godot-agent/commit/ca8d5ddcd6cad2281c108ce34f4edddc6c352448))
* **gda:** restore pre-install project state on daemon uninstall and report the full mutation set ([#680](https://github.com/aigengame/godot-agent/issues/680)) ([1b98fcd](https://github.com/aigengame/godot-agent/commit/1b98fcdc42712f07b8a905793395f2457705e7fe))
* **gda:** surface a failed rollback on the daemon-start exception path ([#689](https://github.com/aigengame/godot-agent/issues/689)) ([75e8ed6](https://github.com/aigengame/godot-agent/commit/75e8ed6a91fe9af02048d1f7ce009e255b93308c))
* **gda:** tell a sandbox-denied window server from an absent display ([#667](https://github.com/aigengame/godot-agent/issues/667)) ([#694](https://github.com/aigengame/godot-agent/issues/694)) ([1f3b96e](https://github.com/aigengame/godot-agent/commit/1f3b96e07d89b154e88d0dec91c2254d50fab965))

## [0.9.0](https://github.com/aigengame/godot-agent/compare/v0.8.1...v0.9.0) (2026-07-31)


### Features

* **mcp:** advertise a public cache hint on tools/list ([#605](https://github.com/aigengame/godot-agent/issues/605)) ([a723942](https://github.com/aigengame/godot-agent/commit/a7239425524411bfc5fba0e0016e0708379e80e7))
* **mcp:** migrate gda-mcp to MCP SDK v2 dual-era stdio server ([#603](https://github.com/aigengame/godot-agent/issues/603)) ([d130f8f](https://github.com/aigengame/godot-agent/commit/d130f8f9e7f3b8140db043568d68d6c8fa3dd6d6))


### Bug Fixes

* **skills:** state skill — cross-session Backlog with filtered inheritance ([#499](https://github.com/aigengame/godot-agent/issues/499)) ([ae97bbd](https://github.com/aigengame/godot-agent/commit/ae97bbda6e4d6b1069db24f8701e6c2123ff25c4))

## [0.8.1](https://github.com/aigengame/godot-agent/compare/v0.8.0...v0.8.1) (2026-07-10)


### Bug Fixes

* **panda-editor:** revert [#473](https://github.com/aigengame/godot-agent/issues/473) spawn-latch workaround now gda 0.8.0 ships game-set verified ([#482](https://github.com/aigengame/godot-agent/issues/482)) ([032a90f](https://github.com/aigengame/godot-agent/commit/032a90fdc1481c3b07a165bab84cc5007ffb9251))

## [0.8.0](https://github.com/aigengame/godot-agent/compare/v0.7.0...v0.8.0) (2026-07-08)


### Features

* **panda-assets:** Tool Script asset-pipeline skeleton + Obstacle tracer ([#439](https://github.com/aigengame/godot-agent/issues/439)) ([#477](https://github.com/aigengame/godot-agent/issues/477)) ([f0dc693](https://github.com/aigengame/godot-agent/commit/f0dc6934392d3bf8d3418b1dda7eadada1496e92))
* **panda-balancing:** SD-ODE model + predict report ([#440](https://github.com/aigengame/godot-agent/issues/440)) ([#475](https://github.com/aigengame/godot-agent/issues/475)) ([3a50b09](https://github.com/aigengame/godot-agent/commit/3a50b090ee27a3112cf06e46374b1f48cbbc2187))
* **panda-editor:** numeric hand-tune forms + debug palette ([#441](https://github.com/aigengame/godot-agent/issues/441)) ([#476](https://github.com/aigengame/godot-agent/issues/476)) ([3192e82](https://github.com/aigengame/godot-agent/commit/3192e823e9f0b0d274405e8d9a5b3e4d2b32a195))


### Bug Fixes

* **game:** report live set verification ([#474](https://github.com/aigengame/godot-agent/issues/474)) ([27df14c](https://github.com/aigengame/godot-agent/commit/27df14cd98611c40eee38ca2999d4f4e3c9c0e47))

## [0.7.0](https://github.com/aigengame/godot-agent/compare/v0.6.2...v0.7.0) (2026-07-07)


### Features

* **input:** add sequence mouse drag gesture ([#467](https://github.com/aigengame/godot-agent/issues/467)) ([ebbcc83](https://github.com/aigengame/godot-agent/commit/ebbcc83b09a9c03147b4952cfbb382f29cad8b50))


### Bug Fixes

* **input:** document stale tracked mouse position ([#465](https://github.com/aigengame/godot-agent/issues/465)) ([989d3f9](https://github.com/aigengame/godot-agent/commit/989d3f9322635274995405ddc2c1793517839e68))
* **node:** support Control.position writes ([#466](https://github.com/aigengame/godot-agent/issues/466)) ([dc838ee](https://github.com/aigengame/godot-agent/commit/dc838eecf54555de0ee0085a256c499523342557))

## [0.6.2](https://github.com/aigengame/godot-agent/compare/v0.6.1...v0.6.2) (2026-07-06)


### Bug Fixes

* **export:** report native export progress ([#432](https://github.com/aigengame/godot-agent/issues/432)) ([9a42a49](https://github.com/aigengame/godot-agent/commit/9a42a490975106c56562816163b420eae880cf3d))

## [0.6.1](https://github.com/aigengame/godot-agent/compare/v0.6.0...v0.6.1) (2026-07-06)


### Bug Fixes

* **value-coercion:** preserve JSON container integer types ([#428](https://github.com/aigengame/godot-agent/issues/428)) ([51d442a](https://github.com/aigengame/godot-agent/commit/51d442ab3f921963e79186ad192fb3932015c9fa))

## [0.6.0](https://github.com/aigengame/godot-agent/compare/v0.5.0...v0.6.0) (2026-07-05)


### Features

* **game:** address script variables in live get/set ([#424](https://github.com/aigengame/godot-agent/issues/424)) ([c437c6e](https://github.com/aigengame/godot-agent/commit/c437c6ebb77cbe5c009c883c866959429fb813f4))

## [0.5.0](https://github.com/aigengame/godot-agent/compare/v0.4.0...v0.5.0) (2026-07-05)


### Features

* **game:** add rendered Control rect live command ([#420](https://github.com/aigengame/godot-agent/issues/420)) ([0a550fb](https://github.com/aigengame/godot-agent/commit/0a550fb6f49d5b793b3ec89683fa2eabe63737a6))

## [0.4.0](https://github.com/aigengame/godot-agent/compare/v0.3.1...v0.4.0) (2026-07-05)


### Features

* **node:** add child index insertion and reorder ([#416](https://github.com/aigengame/godot-agent/issues/416)) ([1c5e9e0](https://github.com/aigengame/godot-agent/commit/1c5e9e0488d66e860b01ba29cec2959bd44faf0c))

## [0.3.1](https://github.com/aigengame/godot-agent/compare/v0.3.0...v0.3.1) (2026-07-05)


### Bug Fixes

* **export:** resolve export output paths ([#411](https://github.com/aigengame/godot-agent/issues/411)) ([84cfd90](https://github.com/aigengame/godot-agent/commit/84cfd9019a8803daa3446ea88e24f0185b898591))

## [0.3.0](https://github.com/aigengame/godot-agent/compare/v0.2.1...v0.3.0) (2026-07-04)


### Features

* **node:** scene instancing via node add --instance ([#404](https://github.com/aigengame/godot-agent/issues/404)) ([dec0906](https://github.com/aigengame/godot-agent/commit/dec09065d41093cba2a0cb3a5bfef12e2ae25726))


### Bug Fixes

* **scene:** preserve instance stubs on mutation ([#407](https://github.com/aigengame/godot-agent/issues/407)) ([0495976](https://github.com/aigengame/godot-agent/commit/04959764742582a377c268d2aad17788ede8e7eb))
* **scene:** surface static scene instance identity ([#410](https://github.com/aigengame/godot-agent/issues/410)) ([1eac135](https://github.com/aigengame/godot-agent/commit/1eac135a96d410cfc49d70075b9cc74b01389690))

## [0.2.1](https://github.com/aigengame/godot-agent/compare/v0.2.0...v0.2.1) (2026-07-04)


### Bug Fixes

* **input:** add physics-clock input sequence duration ([#395](https://github.com/aigengame/godot-agent/issues/395)) ([ce5b69f](https://github.com/aigengame/godot-agent/commit/ce5b69fa0f55ad727d7d98cefe5bab6bd6df0f96))
* **scene:** preserve ext_resource ids on mutation ([#394](https://github.com/aigengame/godot-agent/issues/394)) ([b27c2f6](https://github.com/aigengame/godot-agent/commit/b27c2f60630f9acb62d1f25187f818ee709182e2))
* **script:** report missing preload dependencies ([#396](https://github.com/aigengame/godot-agent/issues/396)) ([ae24dba](https://github.com/aigengame/godot-agent/commit/ae24dba96c34c6261bc1eb33e63d08830d76bdfe))

## [0.2.0](https://github.com/aigengame/godot-agent/compare/v0.1.51...v0.2.0) (2026-07-02)


### Features

* **ops:** ADR-0035 value projection — compound Variants to structured JSON ([#386](https://github.com/aigengame/godot-agent/issues/386)) ([11bdbc3](https://github.com/aigengame/godot-agent/commit/11bdbc3980f06aae364e63049b2fadf4fce910a6))
* **project:** structured InputMap action authoring (add-input-action / remove-input-action) ([#385](https://github.com/aigengame/godot-agent/issues/385)) ([ec868bf](https://github.com/aigengame/godot-agent/commit/ec868bf121b95799d5665ec4e1ede14221d5703a))


### Bug Fixes

* **ops:** gate reference-scan decode on extension before reading ([#384](https://github.com/aigengame/godot-agent/issues/384)) ([ab82564](https://github.com/aigengame/godot-agent/commit/ab82564a9e9204dc14d4c3fd5acbd2cd011cf07d))
* **ops:** gate the built-in-class ClassDB probe on class_exists ([#383](https://github.com/aigengame/godot-agent/issues/383)) ([572af52](https://github.com/aigengame/godot-agent/commit/572af529fa4474984838e712d7be8f360577a155))

## [0.1.51](https://github.com/aigengame/godot-agent/compare/v0.1.50...v0.1.51) (2026-07-01)


### Features

* **harness:** public is_daemon_launched() predicate for log gating ([#362](https://github.com/aigengame/godot-agent/issues/362)) ([#367](https://github.com/aigengame/godot-agent/issues/367)) ([c652a5d](https://github.com/aigengame/godot-agent/commit/c652a5d919975e87f7cae13f13ed8c8088753cf0))
* **ops:** assign a Resource to an Object-typed property by res:// ref ([#363](https://github.com/aigengame/godot-agent/issues/363)) ([#369](https://github.com/aigengame/godot-agent/issues/369)) ([e10ca7c](https://github.com/aigengame/godot-agent/commit/e10ca7c306593071d9432bafe6f89042c90dbb55))

## [0.1.50](https://github.com/aigengame/godot-agent/compare/v0.1.49...v0.1.50) (2026-07-01)


### Features

* **ops:** project-local class_name static-scan resolution (ADR-0032) ([#368](https://github.com/aigengame/godot-agent/issues/368)) ([7a2382b](https://github.com/aigengame/godot-agent/commit/7a2382bd4132db2929a0d1e7c269809d6282a58a))

## [0.1.49](https://github.com/aigengame/godot-agent/compare/v0.1.48...v0.1.49) (2026-07-01)


### Bug Fixes

* **cli:** structured project_not_found for an invalid --project, all channels ([#353](https://github.com/aigengame/godot-agent/issues/353)) ([#357](https://github.com/aigengame/godot-agent/issues/357)) ([b24e8e5](https://github.com/aigengame/godot-agent/commit/b24e8e5100b5381b90c0216b7a1b5cedb24c32cc))

## [0.1.48](https://github.com/aigengame/godot-agent/compare/v0.1.47...v0.1.48) (2026-07-01)


### Features

* `gda script run` — user-script passthrough execution (ADR-0031) ([#349](https://github.com/aigengame/godot-agent/issues/349)) ([40fee39](https://github.com/aigengame/godot-agent/commit/40fee39bc4129c53b0f285fed8c2a967af6ae151))
* **resource:** resolve class_name Resource in resource create ([#342](https://github.com/aigengame/godot-agent/issues/342)) ([#347](https://github.com/aigengame/godot-agent/issues/347)) ([4587bf8](https://github.com/aigengame/godot-agent/commit/4587bf82a8cf1fd53c213207eaa4090e538f8ab0))


### Bug Fixes

* **daemon:** session-launch diagnostics + typed live_windowed_unavailable ([#345](https://github.com/aigengame/godot-agent/issues/345)) ([#350](https://github.com/aigengame/godot-agent/issues/350)) ([1a212cb](https://github.com/aigengame/godot-agent/commit/1a212cb1baa57799de3b2fa0d9c99ad6a88f95da))
* **export:** absolutize project so a relative --project works ([#344](https://github.com/aigengame/godot-agent/issues/344)) ([#348](https://github.com/aigengame/godot-agent/issues/348)) ([a3e20ef](https://github.com/aigengame/godot-agent/commit/a3e20ef9c944235bc64edb76a29fbb7c72708959))

## [0.1.47](https://github.com/aigengame/godot-agent/compare/v0.1.46...v0.1.47) (2026-06-28)


### Features

* **state:** cross-session STATE.md daily-report mechanism ([#318](https://github.com/aigengame/godot-agent/issues/318)) ([45ad9ee](https://github.com/aigengame/godot-agent/commit/45ad9ee0996a1b5151964ffb2ec17769285e8892))

## [0.1.46](https://github.com/aigengame/godot-agent/compare/v0.1.45...v0.1.46) (2026-06-27)


### Features

* **project:** add `gda project list` to enumerate ProjectSettings keys ([#312](https://github.com/aigengame/godot-agent/issues/312)) ([#313](https://github.com/aigengame/godot-agent/issues/313)) ([75a0476](https://github.com/aigengame/godot-agent/commit/75a0476f4bacc839b77440266f99ad210e47334e))

## [0.1.45](https://github.com/aigengame/godot-agent/compare/v0.1.44...v0.1.45) (2026-06-26)


### Features

* a shipped build never carries the gda harness ([#297](https://github.com/aigengame/godot-agent/issues/297)) ([d0c0bac](https://github.com/aigengame/godot-agent/commit/d0c0bac358a381a75c8bcb33297096f6e6ed9ae1))

## [0.1.44](https://github.com/aigengame/godot-agent/compare/v0.1.43...v0.1.44) (2026-06-25)


### Bug Fixes

* **skill:** sync SKILL.md live-ops tables to the surface, add a drift gate ([#294](https://github.com/aigengame/godot-agent/issues/294)) ([cdaf8c2](https://github.com/aigengame/godot-agent/commit/cdaf8c258eb19c3aafdb2d9ee1aadf43d73126c3))

## [0.1.43](https://github.com/aigengame/godot-agent/compare/v0.1.42...v0.1.43) (2026-06-25)


### Features

* **skill:** install into a known agent's skills dir via --provider/--scope ([#292](https://github.com/aigengame/godot-agent/issues/292)) ([04421ce](https://github.com/aigengame/godot-agent/commit/04421ce88635700081e6155319965bb6742fe9b4))

## [0.1.42](https://github.com/aigengame/godot-agent/compare/v0.1.41...v0.1.42) (2026-06-25)


### Features

* **logger:** gda_log() opt-in rich record protocol ([#288](https://github.com/aigengame/godot-agent/issues/288)) ([14293da](https://github.com/aigengame/godot-agent/commit/14293da088bc48af2f18c460e7e60676fca61dd5))

## [0.1.41](https://github.com/aigengame/godot-agent/compare/v0.1.40...v0.1.41) (2026-06-25)


### Features

* **daemon:** run a chosen scene via daemon start --scene ([#285](https://github.com/aigengame/godot-agent/issues/285)) ([b24191d](https://github.com/aigengame/godot-agent/commit/b24191d0282891e0e663b368ec44a5bf8c98c979))
* **diag:** error callstacks in diag errors ([#286](https://github.com/aigengame/godot-agent/issues/286)) ([ae0c41c](https://github.com/aigengame/godot-agent/commit/ae0c41ce434db7eb7e5b354f4b89f889c235e9a0))

## [0.1.40](https://github.com/aigengame/godot-agent/compare/v0.1.39...v0.1.40) (2026-06-25)


### Features

* **logger:** structured runtime log channel via gda logger tail ([#284](https://github.com/aigengame/godot-agent/issues/284)) ([64226e9](https://github.com/aigengame/godot-agent/commit/64226e9b1c4ed69931ff5b4bbe88bf97b503d8bf))

## [0.1.39](https://github.com/aigengame/godot-agent/compare/v0.1.38...v0.1.39) (2026-06-24)


### Bug Fixes

* restructure README & package metadata around the user's fastest path ([#276](https://github.com/aigengame/godot-agent/issues/276)) ([a029da7](https://github.com/aigengame/godot-agent/commit/a029da72b1c2bce10c9e7e7c02e6e219547089c6))

## [0.1.38](https://github.com/aigengame/godot-agent/compare/v0.1.37...v0.1.38) (2026-06-24)


### Bug Fixes

* correct the exit-code ABI table (missing exit 6) + reframe positioning ([#274](https://github.com/aigengame/godot-agent/issues/274)) ([79003a1](https://github.com/aigengame/godot-agent/commit/79003a16147a479c4fa48a8a67d83dbc4b312f28))

## [0.1.37](https://github.com/aigengame/godot-agent/compare/v0.1.36...v0.1.37) (2026-06-24)


### Features

* add the gda skill command and bundled SKILL.md ([#270](https://github.com/aigengame/godot-agent/issues/270)) ([17b380c](https://github.com/aigengame/godot-agent/commit/17b380c6736be2bc24a4f5619a5dab06685e24d9))

## [0.1.36](https://github.com/aigengame/godot-agent/compare/v0.1.35...v0.1.36) (2026-06-23)


### Bug Fixes

* correct outdated README and refresh package description ([#262](https://github.com/aigengame/godot-agent/issues/262)) ([2fb7d0d](https://github.com/aigengame/godot-agent/commit/2fb7d0d20b57eba329ec13d47591f4bf6d509d22))

## [0.1.35](https://github.com/aigengame/godot-agent/compare/v0.1.34...v0.1.35) (2026-06-23)


### Features

* **daemon:** report running daemon's windowed mode via `daemon status` ([#251](https://github.com/aigengame/godot-agent/issues/251)) ([#255](https://github.com/aigengame/godot-agent/issues/255)) ([73e15ab](https://github.com/aigengame/godot-agent/commit/73e15abaad9dec1a7fb44fb9a38d471af41d0950))

## [0.1.34](https://github.com/aigengame/godot-agent/compare/v0.1.33...v0.1.34) (2026-06-23)


### Features

* gda harness lifecycle — version self-sync and paired uninstall ([#225](https://github.com/aigengame/godot-agent/issues/225)) ([#247](https://github.com/aigengame/godot-agent/issues/247)) ([967b679](https://github.com/aigengame/godot-agent/commit/967b679946b396f613af2228f808d7f08ed75db6))
* screen — runtime viewport capture of the running game ([#222](https://github.com/aigengame/godot-agent/issues/222)) ([#248](https://github.com/aigengame/godot-agent/issues/248)) ([4c7eab3](https://github.com/aigengame/godot-agent/commit/4c7eab38fab817ff84c3712582042aa585cd2c35))
* surface live-stack constraints in --schema ([#233](https://github.com/aigengame/godot-agent/issues/233)) ([#245](https://github.com/aigengame/godot-agent/issues/245)) ([430f9f6](https://github.com/aigengame/godot-agent/commit/430f9f67da4f477fc8185105de6c934b72eb0253))

## [0.1.33](https://github.com/aigengame/godot-agent/compare/v0.1.32...v0.1.33) (2026-06-22)


### Features

* input — runtime input simulation into the running game ([#221](https://github.com/aigengame/godot-agent/issues/221)) ([#242](https://github.com/aigengame/godot-agent/issues/242)) ([13fcd91](https://github.com/aigengame/godot-agent/commit/13fcd91cd82d606eb7bfd12a84c9cb9f82fec60c))

## [0.1.32](https://github.com/aigengame/godot-agent/compare/v0.1.31...v0.1.32) (2026-06-22)


### Features

* diag — runtime diagnostics via a daemon-owned per-session log ([#224](https://github.com/aigengame/godot-agent/issues/224)) ([#240](https://github.com/aigengame/godot-agent/issues/240)) ([a773fc4](https://github.com/aigengame/godot-agent/commit/a773fc4b6df91ddcbbc6e57deb1d8862075ecb0d))

## [0.1.31](https://github.com/aigengame/godot-agent/compare/v0.1.30...v0.1.31) (2026-06-22)


### Features

* perf — runtime performance monitoring + the time-windowed live base ([#223](https://github.com/aigengame/godot-agent/issues/223)) ([#239](https://github.com/aigengame/godot-agent/issues/239)) ([385ecb8](https://github.com/aigengame/godot-agent/commit/385ecb8a1ba8ffee03da1f9ce5fbcb057c6ab799))

## [0.1.30](https://github.com/aigengame/godot-agent/compare/v0.1.29...v0.1.30) (2026-06-22)


### Features

* game get/set — live runtime node property get/set ([#220](https://github.com/aigengame/godot-agent/issues/220)) ([#237](https://github.com/aigengame/godot-agent/issues/237)) ([bdee34f](https://github.com/aigengame/godot-agent/commit/bdee34f79d8bfb81368bf8323355615d32755d74))

## [0.1.29](https://github.com/aigengame/godot-agent/compare/v0.1.28...v0.1.29) (2026-06-22)


### Features

* atomic headless writes with file_changed_externally guard ([#226](https://github.com/aigengame/godot-agent/issues/226)) ([#234](https://github.com/aigengame/godot-agent/issues/234)) ([86bc504](https://github.com/aigengame/godot-agent/commit/86bc50482d7f46b4389b4ed9d73209e078271434))

## [0.1.28](https://github.com/aigengame/godot-agent/compare/v0.1.27...v0.1.28) (2026-06-22)


### Features

* surface execution kind in --schema ([#230](https://github.com/aigengame/godot-agent/issues/230)) ([#232](https://github.com/aigengame/godot-agent/issues/232)) ([b2b0ea8](https://github.com/aigengame/godot-agent/commit/b2b0ea865f973d0240ee1ca8f188b51298e11d7d))

## [0.1.27](https://github.com/aigengame/godot-agent/compare/v0.1.26...v0.1.27) (2026-06-21)


### Features

* gda-daemon bootstrap — Phase-2 live operations end-to-end ([#7](https://github.com/aigengame/godot-agent/issues/7)) ([#229](https://github.com/aigengame/godot-agent/issues/229)) ([578f39c](https://github.com/aigengame/godot-agent/commit/578f39c909290333f92d49658b5c0380325eb351))

## [0.1.26](https://github.com/aigengame/godot-agent/compare/v0.1.25...v0.1.26) (2026-06-20)


### Features

* **gda-mcp:** follow active project on roots/list_changed ([#209](https://github.com/aigengame/godot-agent/issues/209)) ([#217](https://github.com/aigengame/godot-agent/issues/217)) ([f5e3093](https://github.com/aigengame/godot-agent/commit/f5e3093f04c591736cafba213d716f4d25cecc54))

## [0.1.25](https://github.com/aigengame/godot-agent/compare/v0.1.24...v0.1.25) (2026-06-20)


### Bug Fixes

* **readme:** render the title image on PyPI via an absolute URL ([#215](https://github.com/aigengame/godot-agent/issues/215)) ([773e446](https://github.com/aigengame/godot-agent/commit/773e4461f1fee70dc9f7cd0b04066e65e651adee))

## [0.1.24](https://github.com/aigengame/godot-agent/compare/v0.1.23...v0.1.24) (2026-06-20)


### Features

* **packaging:** render README on PyPI and add project metadata ([#212](https://github.com/aigengame/godot-agent/issues/212)) ([3dfc2ff](https://github.com/aigengame/godot-agent/commit/3dfc2ff18c08be2378a24a5e8df93228af1d5fd7))

## [0.1.23](https://github.com/aigengame/godot-agent/compare/v0.1.22...v0.1.23) (2026-06-19)


### Features

* **gda-mcp:** project-context resolution via portable precedence ([#194](https://github.com/aigengame/godot-agent/issues/194)) ([#205](https://github.com/aigengame/godot-agent/issues/205)) ([6058dc4](https://github.com/aigengame/godot-agent/commit/6058dc435e414c586d3ffab295bfbdd9e1dc8425))

## [0.1.22](https://github.com/aigengame/godot-agent/compare/v0.1.21...v0.1.22) (2026-06-19)


### Features

* **gda-mcp:** generated stdio MCP server over the gda CLI ([#193](https://github.com/aigengame/godot-agent/issues/193)) ([#203](https://github.com/aigengame/godot-agent/issues/203)) ([14de65d](https://github.com/aigengame/godot-agent/commit/14de65dd576d4c485feaf0a2feb6fdd98459bc48))

## [0.1.21](https://github.com/aigengame/godot-agent/compare/v0.1.20...v0.1.21) (2026-06-18)


### Features

* **gda:** uniform --params-json structured params-input + normalization parity ([#201](https://github.com/aigengame/godot-agent/issues/201)) ([65ed2e6](https://github.com/aigengame/godot-agent/commit/65ed2e6b43f5243285049f7f6794e98a265d8b62))

## [0.1.20](https://github.com/aigengame/godot-agent/compare/v0.1.19...v0.1.20) (2026-06-17)


### Features

* **gda:** add aggregate-schema meta command (whole-surface dump) ([#196](https://github.com/aigengame/godot-agent/issues/196)) ([6e1c8f4](https://github.com/aigengame/godot-agent/commit/6e1c8f42a100affe0bcc8931e290dfd74e92fcb8))

## [0.1.19](https://github.com/aigengame/godot-agent/compare/v0.1.18...v0.1.19) (2026-06-16)


### Features

* **export:** run — add --mode + --output overrides ([#170](https://github.com/aigengame/godot-agent/issues/170)) ([#174](https://github.com/aigengame/godot-agent/issues/174)) ([ad3b2b5](https://github.com/aigengame/godot-agent/commit/ad3b2b5fbf8a2dcc07e2a5f69406442b3c283882))


### Bug Fixes

* **script:** preserve sibling scripts on re-pack in unimported projects ([#164](https://github.com/aigengame/godot-agent/issues/164)) ([#176](https://github.com/aigengame/godot-agent/issues/176)) ([677bf43](https://github.com/aigengame/godot-agent/commit/677bf438f22a9929e8ec6391d80df7d17309b285))

## [0.1.18](https://github.com/aigengame/godot-agent/compare/v0.1.17...v0.1.18) (2026-06-16)


### Bug Fixes

* **runner:** map launch failures + non-UTF-8 output to structured errors ([#33](https://github.com/aigengame/godot-agent/issues/33)) ([#172](https://github.com/aigengame/godot-agent/issues/172)) ([537d451](https://github.com/aigengame/godot-agent/commit/537d451786cb33e8ef5ff9f4574f8ea21312ea99))

## [0.1.17](https://github.com/aigengame/godot-agent/compare/v0.1.16...v0.1.17) (2026-06-16)


### Features

* **export:** run — export a preset via the headless CLI ([#121](https://github.com/aigengame/godot-agent/issues/121)) ([#169](https://github.com/aigengame/godot-agent/issues/169)) ([9a73c73](https://github.com/aigengame/godot-agent/commit/9a73c737b98951d5ba484daa5721248ddd2c6718))
* **project:** add-autoload + remove-autoload — manage singleton autoloads ([#119](https://github.com/aigengame/godot-agent/issues/119)) ([#167](https://github.com/aigengame/godot-agent/issues/167)) ([0e257b0](https://github.com/aigengame/godot-agent/commit/0e257b006a168f25f54c40014efa3c4bc43ccae2))
* **resource:** set + delete — round out resource-file CRUD ([#120](https://github.com/aigengame/godot-agent/issues/120)) ([#168](https://github.com/aigengame/godot-agent/issues/168)) ([5a506ff](https://github.com/aigengame/godot-agent/commit/5a506ff752f3b7bf8b6c6fac50e5996583c221d7))

## [0.1.16](https://github.com/aigengame/godot-agent/compare/v0.1.15...v0.1.16) (2026-06-16)


### Features

* **asset-file:** shader create/get/set + theme create — headless asset-file authoring ([#115](https://github.com/aigengame/godot-agent/issues/115)) ([#161](https://github.com/aigengame/godot-agent/issues/161)) ([a5e7a57](https://github.com/aigengame/godot-agent/commit/a5e7a57df223da27be59063701f6bc1f4e997050))
* **project:** info + get + set — read/write project.godot headlessly ([#111](https://github.com/aigengame/godot-agent/issues/111)) ([#160](https://github.com/aigengame/godot-agent/issues/160)) ([e528d19](https://github.com/aigengame/godot-agent/commit/e528d193dd3a9cd11a2d88dd01b21d8f4433c5e3))
* **project:** static-analysis reads — find-references, dependencies, find-unused-resources, statistics ([#116](https://github.com/aigengame/godot-agent/issues/116)) ([#163](https://github.com/aigengame/godot-agent/issues/163)) ([0fa395f](https://github.com/aigengame/godot-agent/commit/0fa395fccbaff8a5dd3ae22e69988106d96dee56))

## [0.1.15](https://github.com/aigengame/godot-agent/compare/v0.1.14...v0.1.15) (2026-06-16)


### Features

* **export:** list + get — read-only export-preset discovery ([#114](https://github.com/aigengame/godot-agent/issues/114)) ([#159](https://github.com/aigengame/godot-agent/issues/159)) ([5dbcfd5](https://github.com/aigengame/godot-agent/commit/5dbcfd5e3baaacc1b36390d8032d0ad34848c9af))
* **resource:** create + get — establish the .tres resource tracer ([#112](https://github.com/aigengame/godot-agent/issues/112)) ([#157](https://github.com/aigengame/godot-agent/issues/157)) ([d3a6057](https://github.com/aigengame/godot-agent/commit/d3a6057ddbb636fc7637290c17a694c3cf53dd99))
* **resource:** uid — resolve UID ↔ resource path (both directions) ([#113](https://github.com/aigengame/godot-agent/issues/113)) ([#162](https://github.com/aigengame/godot-agent/issues/162)) ([772fc0c](https://github.com/aigengame/godot-agent/commit/772fc0c7af574d29a77634d03925aa411af7c173))
* **scene:** get-exports — list a scene's nodes' [@export](https://github.com/export) properties ([#58](https://github.com/aigengame/godot-agent/issues/58)) ([#158](https://github.com/aigengame/godot-agent/issues/158)) ([f0bcf57](https://github.com/aigengame/godot-agent/commit/f0bcf5752b459f62f70da05d2f4197d3ee2672da))


### Bug Fixes

* **classify:** distinguish deep scene trees from contract violations ([#156](https://github.com/aigengame/godot-agent/issues/156)) ([fea7d72](https://github.com/aigengame/godot-agent/commit/fea7d7213c44f02b3b2473eacba08e40e6ea2669))

## [0.1.14](https://github.com/aigengame/godot-agent/compare/v0.1.13...v0.1.14) (2026-06-15)


### Features

* **node:** connect-signal + disconnect-signal — wire signals to methods ([#57](https://github.com/aigengame/godot-agent/issues/57)) ([#150](https://github.com/aigengame/godot-agent/issues/150)) ([32b8504](https://github.com/aigengame/godot-agent/commit/32b8504b5d8534ed5041b6fdd1bec92718065a60))

## [0.1.13](https://github.com/aigengame/godot-agent/compare/v0.1.12...v0.1.13) (2026-06-15)


### Features

* **script:** attach overwrites-and-reports the displaced script ([#132](https://github.com/aigengame/godot-agent/issues/132)) ([#149](https://github.com/aigengame/godot-agent/issues/149)) ([1b81b46](https://github.com/aigengame/godot-agent/commit/1b81b461922c76c24a10676a8340ea7d09e50493))

## [0.1.12](https://github.com/aigengame/godot-agent/compare/v0.1.11...v0.1.12) (2026-06-15)


### Bug Fixes

* **script:** validate at the script's real res:// path ([#131](https://github.com/aigengame/godot-agent/issues/131)) ([#146](https://github.com/aigengame/godot-agent/issues/146)) ([037ba3d](https://github.com/aigengame/godot-agent/commit/037ba3d57a1fda1196b35e4ffc63139cf3a4ccc3))

## [0.1.11](https://github.com/aigengame/godot-agent/compare/v0.1.10...v0.1.11) (2026-06-15)


### Bug Fixes

* **script:** attach distinguishes type incompatibility from compile failure ([#136](https://github.com/aigengame/godot-agent/issues/136)) ([#137](https://github.com/aigengame/godot-agent/issues/137)) ([169d7a5](https://github.com/aigengame/godot-agent/commit/169d7a55df9395a47326a94ddcff88ee0ba5de20))

## [0.1.10](https://github.com/aigengame/godot-agent/compare/v0.1.9...v0.1.10) (2026-06-15)


### Features

* **script:** script set + script validate + script attach — edit, compile-check, bind ([#118](https://github.com/aigengame/godot-agent/issues/118)) ([#129](https://github.com/aigengame/godot-agent/issues/129)) ([aa60a5b](https://github.com/aigengame/godot-agent/commit/aa60a5bc5586ced92bfdc3694bb5014ff3448e96))

## [0.1.9](https://github.com/aigengame/godot-agent/compare/v0.1.8...v0.1.9) (2026-06-13)


### Features

* **script:** script list + script delete — round out script-file CRUD ([#117](https://github.com/aigengame/godot-agent/issues/117)) ([#127](https://github.com/aigengame/godot-agent/issues/127)) ([56926a3](https://github.com/aigengame/godot-agent/commit/56926a38002e97397519f2427ae579ea9006accc))

## [0.1.8](https://github.com/aigengame/godot-agent/compare/v0.1.7...v0.1.8) (2026-06-13)


### Features

* **script:** script create + script get — script-group tracer ([#110](https://github.com/aigengame/godot-agent/issues/110)) ([#123](https://github.com/aigengame/godot-agent/issues/123)) ([24cd5c5](https://github.com/aigengame/godot-agent/commit/24cd5c5e6427ea27c59bf4dc0915d1584913ef5b))

## [0.1.7](https://github.com/aigengame/godot-agent/compare/v0.1.6...v0.1.7) (2026-06-13)


### Features

* **node:** node get + node set — node property read/write ([#55](https://github.com/aigengame/godot-agent/issues/55)) ([#108](https://github.com/aigengame/godot-agent/issues/108)) ([ddb0135](https://github.com/aigengame/godot-agent/commit/ddb013583fb4bf880a62d385c86e2a94b57644ba))

## [0.1.6](https://github.com/aigengame/godot-agent/compare/v0.1.5...v0.1.6) (2026-06-13)


### Features

* **schema:** emit a uniform error envelope in --schema ([#43](https://github.com/aigengame/godot-agent/issues/43)) ([#104](https://github.com/aigengame/godot-agent/issues/104)) ([015d72c](https://github.com/aigengame/godot-agent/commit/015d72c6e051e629b8cd8b5852e96f613a73c0b8))

## [0.1.5](https://github.com/aigengame/godot-agent/compare/v0.1.4...v0.1.5) (2026-06-13)


### Bug Fixes

* **release:** single-authority version model — retire escape hatch, keep uv.lock in lockstep ([#98](https://github.com/aigengame/godot-agent/issues/98)) ([4e6aa7f](https://github.com/aigengame/godot-agent/commit/4e6aa7fea046a4d3dd2fcddb707bcc236342b0e4))

## [0.1.4](https://github.com/aigengame/godot-agent/compare/v0.1.3...v0.1.4) (2026-06-13)


### Bug Fixes

* **release:** build release artifacts from the tagged commit, not push HEAD ([#91](https://github.com/aigengame/godot-agent/issues/91)) ([11e4030](https://github.com/aigengame/godot-agent/commit/11e40301f3158be596eefa72f1dea54ea681ba8b))
* **release:** gate release-PR maintenance on the manifest version's tag ([#89](https://github.com/aigengame/godot-agent/issues/89)) ([2bb801b](https://github.com/aigengame/godot-agent/commit/2bb801b57b5ae9d9d3917fbdf50ae81c7de438bb))
* **release:** isolate workflow_dispatch from the push concurrency lane ([#93](https://github.com/aigengame/godot-agent/issues/93)) ([7799357](https://github.com/aigengame/godot-agent/commit/77993578686cfac6574b190eb9f33f032a1c0293))
* **release:** make the release publish idempotent with --clobber ([#92](https://github.com/aigengame/godot-agent/issues/92)) ([41cfcc8](https://github.com/aigengame/godot-agent/commit/41cfcc8cb132bcf0062ea0df89ed3aa0423176b6))


### Documentation

* **adr:** document wedged-draft recovery and the residual failure state ([#96](https://github.com/aigengame/godot-agent/issues/96)) ([8a750b8](https://github.com/aigengame/godot-agent/commit/8a750b82eac52841559e426a114f5e17e03a6eb7))

## [0.1.3](https://github.com/aigengame/godot-agent/compare/v0.1.2...v0.1.3) (2026-06-12)

Spurious release produced by the release-automation draft-tag race
([#79](https://github.com/aigengame/godot-agent/issues/79)); no changes over
0.1.2 beyond release plumbing. Kept as-is per the fix-forward decision.

## [0.1.2](https://github.com/aigengame/godot-agent/compare/v0.1.1...v0.1.2) (2026-06-12)

Spurious release produced by the same race
([#79](https://github.com/aigengame/godot-agent/issues/79)); identical to
0.1.1 plus documentation. Kept as-is per the fix-forward decision.

## [0.1.1](https://github.com/aigengame/godot-agent/compare/v0.1.0...v0.1.1) (2026-06-12)


### Features

* **cli:** add root version option ([6490d6c](https://github.com/aigengame/godot-agent/commit/6490d6ca10d3a7add84297a450e9fe1a918fae41))
* **cli:** add root version option ([959bead](https://github.com/aigengame/godot-agent/commit/959bead163ab42d5913369e0d0ab8a8b0e51baf5)), closes [#48](https://github.com/aigengame/godot-agent/issues/48)
* **node:** add gda node add + node list, the node-group tracer ([e294ca2](https://github.com/aigengame/godot-agent/commit/e294ca23fa55e8ea5f398d8b29250edeed3b3394)), closes [#53](https://github.com/aigengame/godot-agent/issues/53)
* **node:** collapse --parent strictness into a canonical-segment rule ([5fc3591](https://github.com/aigengame/godot-agent/commit/5fc359138a155431c619c9197f514f33c35c47d4)), closes [#66](https://github.com/aigengame/godot-agent/issues/66)
* **node:** enforce canonical parent paths in node add ([c484f2d](https://github.com/aigengame/godot-agent/commit/c484f2d0597bd12258a44f140d41cc88010d890d))
* **node:** gda node add + node list — the node-group tracer ([42679ea](https://github.com/aigengame/godot-agent/commit/42679eac6f515de666bf583a4856beed253d95aa))
* **node:** reject '..' segments in node add --parent ([c76aa55](https://github.com/aigengame/godot-agent/commit/c76aa556c2ce15234926ad4bdd8dfacc065fda3c)), closes [#66](https://github.com/aigengame/godot-agent/issues/66)
* **node:** reject empty segments in node add --parent ([51aab71](https://github.com/aigengame/godot-agent/commit/51aab713b3462c31f9650d4bece5fedea7380919)), closes [#66](https://github.com/aigengame/godot-agent/issues/66)
* **node:** reject redundant '.' segments in node add --parent ([0447f5f](https://github.com/aigengame/godot-agent/commit/0447f5fd068c11b45d2ace15f32ae92d26f7fd70)), closes [#66](https://github.com/aigengame/godot-agent/issues/66)
* **scene:** add scene create/get commands with shared --schema emission ([f1262bf](https://github.com/aigengame/godot-agent/commit/f1262bf8af86a134a666b7824ec266dfd0329304)), closes [#18](https://github.com/aigengame/godot-agent/issues/18)
* **scene:** add scene list + scene delete to round out scene-file CRUD ([#71](https://github.com/aigengame/godot-agent/issues/71)) ([b60504d](https://github.com/aigengame/godot-agent/commit/b60504df2116b6215fb481c3f6cb7f75d941b273))
* **scene:** implement headless scene ops with structured failure codes ([a401f3a](https://github.com/aigengame/godot-agent/commit/a401f3a3c7447805b60219838d19a784d462af93)), closes [#18](https://github.com/aigengame/godot-agent/issues/18)
* **scene:** run domain commands against an explicit project context ([d69575c](https://github.com/aigengame/godot-agent/commit/d69575c48532910b7cc302d76aa682e35a3f2013)), closes [#32](https://github.com/aigengame/godot-agent/issues/32) [#18](https://github.com/aigengame/godot-agent/issues/18)


### Bug Fixes

* **cli:** make --schema yield to --help, reject malformed argv, and bind a bool ([a2da6bc](https://github.com/aigengame/godot-agent/commit/a2da6bc926f9d1b462643dddee1a1dd3213f7e29))
* **cli:** make --schema yield to --help, reject malformed argv, and bind a bool ([d8a65de](https://github.com/aigengame/godot-agent/commit/d8a65de76e6a86a9af897ff05239836345685c82)), closes [#36](https://github.com/aigengame/godot-agent/issues/36)
* **errors:** classify environment failures by typed launch_failure, not exit code ([e1b4add](https://github.com/aigengame/godot-agent/commit/e1b4add5fc2fd20cb540fc938dfc6c85b2a8026f))
* **errors:** classify environment failures by typed launch_failure, not exit code ([54a0dd7](https://github.com/aigengame/godot-agent/commit/54a0dd7a00f6be84ffe03fdb8806bca0343a0449)), closes [#15](https://github.com/aigengame/godot-agent/issues/15)
* **gda:** report operation errors via sentinel envelopes ([33de1e9](https://github.com/aigengame/godot-agent/commit/33de1e9087cbbee2f6868d0c0ac99a344294d1b2)), closes [#38](https://github.com/aigengame/godot-agent/issues/38)
* **node:** refuse node add when a declared node class degrades on load ([7d99a50](https://github.com/aigengame/godot-agent/commit/7d99a50a7e678a2dc5b702930ca782b980ee03ff)), closes [#64](https://github.com/aigengame/godot-agent/issues/64)
* **node:** refuse node add when instanced sub-scenes vanish on load ([a78e321](https://github.com/aigengame/godot-agent/commit/a78e32186a77004f2170fb4cf1e592ba3cdf218d))
* **node:** refuse node add when instanced sub-scenes vanish on load ([b53a673](https://github.com/aigengame/godot-agent/commit/b53a673b8b82160dd4523167f281a9641f2c86f1)), closes [#64](https://github.com/aigengame/godot-agent/issues/64)
* **node:** refuse node add when the scene instantiates to null ([3e8da77](https://github.com/aigengame/godot-agent/commit/3e8da77bf4c08e2beec8270def4a8318e138fb87)), closes [#64](https://github.com/aigengame/godot-agent/issues/64)
* **node:** report a broken registered class_name as uninstantiable_script ([6331e1a](https://github.com/aigengame/godot-agent/commit/6331e1a84216fa6e93bb2ac433fd87d99f2ae420))
* **node:** report a broken registered class_name as uninstantiable_script ([4d10811](https://github.com/aigengame/godot-agent/commit/4d10811f8d2d0363cc506849ff4356a80d2bd22a)), closes [#65](https://github.com/aigengame/godot-agent/issues/65)
* **ops:** guarantee a single clean process exit for every dispatch ([91933ed](https://github.com/aigengame/godot-agent/commit/91933ed76b77395ef35508662375d3bfe75fc479)), closes [#31](https://github.com/aigengame/godot-agent/issues/31) [#18](https://github.com/aigengame/godot-agent/issues/18)
* **parser:** take the last end sentinel so payload content can't truncate the result ([80cb857](https://github.com/aigengame/godot-agent/commit/80cb857d279679b88f32b7bada88b9ad75ec19a5))
* **parser:** take the last end sentinel so payload content can't truncate the result ([5503a3f](https://github.com/aigengame/godot-agent/commit/5503a3f58daf4506dafb204ec8a24c6439ac2095)), closes [#34](https://github.com/aigengame/godot-agent/issues/34)
* **scene:** harden scene create integrity ([3b0ea9b](https://github.com/aigengame/godot-agent/commit/3b0ea9b09278b036d5d3f20326101428cfc70e0c))
* **scene:** harden scene create integrity ([b051939](https://github.com/aigengame/godot-agent/commit/b051939e21de6862fa19336b8ed07f327fa439c0)), closes [#35](https://github.com/aigengame/godot-agent/issues/35)
* **scene:** read scene state without executing scene code ([83d76f9](https://github.com/aigengame/godot-agent/commit/83d76f9e102be7104838557db9dde82da2a5b415)), closes [#30](https://github.com/aigengame/godot-agent/issues/30) [#18](https://github.com/aigengame/godot-agent/issues/18)


### Documentation

* **catalog:** annotate scene/node slices with their issue refs ([33dd8ec](https://github.com/aigengame/godot-agent/commit/33dd8ec47419eeee74b5b4e489e632b0db406ee8))
* **catalog:** annotate scene/node slices with their issue refs ([7bcbfd5](https://github.com/aigengame/godot-agent/commit/7bcbfd57ca63150af155b8543b86218b1678d947))
* **catalog:** cover degraded node classes in the integrity boundary ([80675cf](https://github.com/aigengame/godot-agent/commit/80675cf505652211658b663a8ed6e10e9ca6b58b)), closes [#64](https://github.com/aigengame/godot-agent/issues/64)
* **catalog:** document node add type resolution and uninstantiable_script ([3e94bdf](https://github.com/aigengame/godot-agent/commit/3e94bdfded0792e983304e674fa537014631a8ee)), closes [#65](https://github.com/aigengame/godot-agent/issues/65)
* **catalog:** document strict canonical node-path addressing ([14a25e4](https://github.com/aigengame/godot-agent/commit/14a25e4a36b1cf4567ea566620be3fff4b3ff253)), closes [#66](https://github.com/aigengame/godot-agent/issues/66)
* **catalog:** document the node-mutation integrity boundary ([1b93663](https://github.com/aigengame/godot-agent/commit/1b93663db2caf66b57192bf4972b53180eea8f8e)), closes [#64](https://github.com/aigengame/godot-agent/issues/64)
* **catalog:** mark node add/list shipped and document node-path addressing ([2b67bb0](https://github.com/aigengame/godot-agent/commit/2b67bb03df6e7aa94cda95dee9b585770103e5a4))
* fix rfind cross-references in ADR-0002 and the security test docstring ([b451f48](https://github.com/aigengame/godot-agent/commit/b451f48a2e082f0339925b9a4d81ee261c23f51c)), closes [#34](https://github.com/aigengame/godot-agent/issues/34)
* mark scene create/get shipped and document the round-trip ([31ea506](https://github.com/aigengame/godot-agent/commit/31ea506688461617c15b1c53903e2dc34ca3d5af)), closes [#18](https://github.com/aigengame/godot-agent/issues/18)
* **readme:** add workflow badges ([13df10a](https://github.com/aigengame/godot-agent/commit/13df10ac633f1834adde3db71d756e46cc24593b)), closes [#28](https://github.com/aigengame/godot-agent/issues/28)
* **readme:** keep project status at capability level, defer detail to the catalog ([195402d](https://github.com/aigengame/godot-agent/commit/195402d4bfd6fdb2f2e662d243441a10579da585))
* **readme:** state the bare-vs---json output convention for all commands ([2542535](https://github.com/aigengame/godot-agent/commit/2542535c165d5b9a2660ff5ecf8274dda76346bf)), closes [#18](https://github.com/aigengame/godot-agent/issues/18)
