# Changelog

## 0.3.2 — 2026-12-13

- Support the stock MCS8051 AT89C51 and AT89C52 single-unit pinouts, including typed pins and power pins present in the symbol ([#6](https://github.com/Lorentz-Caldfilis/fish-proteus817-skill/issues/6)).
- Preserve dotted port names such as `U1.P1.0` and `U1.P1.0/T2` when connecting pins and checking nets.
- Read and preserve length-prefixed CDB v7 instance data when reopening a schematic saved after simulation. New components start without another instance's stored data.

修复 AT89C51、AT89C52 的导入和带点号端口的连线验证。仿真后保存的 51 + DS18B20 单页工程可以重新打开，另存时保留原器件的状态数据。

## 0.3.1 — 2026-11-07

- Respect `DSH_HOME` during desktop setup, with `--dsh-home` taking precedence and the normal home default retained.
- Keep custom Proteus and NASM paths available to the bounded project and design tools.
- Require measured input and output frequencies for divider and cascade verification, with a check of their actual ratio.
- Improve desktop setup diagnostics and preserve verified resource paths across updates.

- Rewrite the English and Chinese READMEs in a short, human voice, and move the lab record under `docs/release/`. Add a docs map: getting started, configuration, skill usage, CLI, architecture, and troubleshooting.
- Tighten `skills/fish-proteus817/SKILL.md` so the description says when to use it. The skill path and `fish_proteus_design` are unchanged.
- Document the repository layout and an unofficial-tool disclaimer in both READMEs. The Agent Skill remains `skills/fish-proteus817/SKILL.md`; Python packages stay at the repository root.
- Add Ruff configuration, a `dev` extra, and a lint job for the offline tree. Vendored Proteus sources stay excluded so their provenance hashes do not change.
- Ignore common Python, editor, Windows, and Proteus backup artifacts. Stop tracking generated `PUBLIC_MANIFEST.json`; `tools/public_release.py` still writes it into an export.
- Drop unused imports and an unused validator binding.
- Align package, Skill and publication metadata at 0.3.1.

中文：安装器支持 `DSH_HOME`，工具保留自定义 Proteus/NASM 路径，分频验证同时检查实际输入、输出和分频比。README 改成短的人话，中英文各一篇；实测记录挪到 `docs/release/`。Skill 路径不变。另补充仓库结构与非官方免责说明，加入 Ruff 检查，忽略常见 Python、Windows 和 Proteus 备份文件，不再提交导出工具生成的 `PUBLIC_MANIFEST.json`。

## 0.3.0 — 2026-10-29

- Add one-time installation of the Skill and persistent tool into the existing
  DSH desktop profile, with preserved settings, backups and uninstall support.
- Manage tasks by real desktop session, discover installed resources, register
  local projects/firmware during work and export editable project copies.
- Fill current revisions internally while preserving explicit stale checks,
  input identities, atomic edits and independent native evidence.
- Rewrite the Skill around natural-language goals and resource selection;
  retain course recipes and the bounded launcher as optional workflows.
- Keep actual desktop, offline and native acceptance results separate in
  the release record. Earlier incomplete runs remain incomplete.

中文：一次安装后通过普通 DSH 桌面会话使用通用工具，自动管理任务和输入，
不再要求日常准备启动参数；课程示例保持可选。

## 0.2.2 — 2026-10-28

Not released as a separate distribution; these repairs are included in 0.3.0.

- Restore placement templates for selected embedded device definitions after
  saving and reopening, so import and placement can occur in different edits.
  Existing definitions are not overwritten; unrelated unsupported definitions
  are not eagerly instantiated.
- Add bounded-launcher terminal progress while retaining final stdout JSON and
  local event evidence. Progress excludes model text, credentials and raw logs.
- Add regression coverage for split requests and process-output handling.
- Document the validated STM32/LOGICSTATE rail self-bindings, avoiding a native
  netlist-compilation failure when only rail voltages and CPU aliases were set.
  Actual checks and package identities accompany the 0.2.2 validation assets;
  the original user failure remains recorded.

中文：修复分次导入/保存重开后无法放置器件的问题，并补充终端进度，
保留冲突拒绝、原始失败和逐版本证据边界。

## 0.2.1 — 2026-10-28

- Prepare the clean public repository `Lorentz-Caldfilis/fish-proteus817-skill`
  with matching bilingual installation links, Skill source metadata and package
  project URLs. Mixed development history remains private.
- State the maintained 0.2.x security scope and the project's Alpha status.
- Add a final release-status entrypoint and distinguish completed 0.2.0 native
  and DSH evidence from historical candidates and this revision's package checks.
- Migrate the DSH model projection's exact public-documentation URL allowlist
  and check that unrelated, lookalike and credential-bearing URLs remain hidden.
  Circuit, simulation, native adapter and integer transport are unchanged.
  New archive identities and executed
  checks are recorded with the corresponding release assets.

中文：本版整理独立公开入口、安全维护范围和最终发行说明，并同步
DSH 帮助链接精确白名单；保留原有
0.2.0 实测与失败边界，不增加仿真功能，也不将旧包哈希视为新包身份。

## 0.2.0 — 2026-10-27

- Make composable circuit design the main workflow; retain `divider`, `cascade`
  and `switch` as optional 8086 recipes with their existing CLI/tool commands.
- Add immutable installed-resource configuration and a public `Library`/`Circuit`
  API for real definitions, blank topologies, recognized existing layouts, atomic
  edits, branches/buses, six terminal kinds, wire labels and power rails.
- Adapt the pinned MIT format/runtime source with separate original/adapted
  identities and retained upstream scope notices.
- Add owned `Session`/`Simulation` interfaces for the supported 8.17 native
  profile, numeric simulation time, six binary inputs, PROGRAM read-back, CM3
  GPIO logs and existing graph CSV analysis.
- Add ELF/Intel HEX identity/format checks and original PA0-to-PA5 firmware
  source with a user-supplied Arm GNU build helper.
- Add `fish_proteus_design`: registered inputs, revision-checked batches,
  one-session runtime sequences, hashed evidence and declarative assertions.
- Add the design architecture, standard, G01–G14 roadmap, precise API
  contracts and independent offline/native acceptance tools.
- Record a passed 13-case native structural batch with file reopening after
  every native save, independent terminal types, 50/51/53-byte properties and
  an ADI-to-file-to-native continuation. Retain failed format cases and their
  corrections; visual and additional compatibility follow-ups stay explicit.
- Record the real generic DSH file phase reaching `file_verified` after 17
  requests and four file assertions. Keep its runtime closure separate. Default the original firmware
  helper to DWARF-2 following actual native-loader compatibility checks.
- Record six actual PA5 0→1→0 sequences: direct LOGICSTATE/LOGICTOGGLE and four
  passive controls through an explicit 3.3 V ADC interface plus digital BUFFER.
  Retain failed direct passive-input cases, raw TLS diagnostics and native
  option normalization separately from successful functional checks.
- Record the corrected reverse-endpoint native wire roundtrip and five original
  synthetic ordering regressions. The source suite recorded 166 tests (13 skipped)
  and 11 additional enabled local checks; Skill and vendor validation passed.
- Record representative native validation of an isolated candidate wheel from
  the 115-file clean tree: matching installed module hashes, native three-way
  structure/save/reopen, five bound controls with SW1 GPIO and spare idempotence,
  reset returning stopped, and fresh 41-row repeated-name CSV. The earlier clean candidate
  suite recorded 161 tests with 16 explicit skips.
- Preserve large JSON integer identities as exact decimal strings at the DSH
  boundary; retain original stdout bytes and hashes locally. Clarify that time
  assertions index the complete native step array. Five new regressions and a
  fresh 9-request DSH run verified the final adapter, including first-attempt
  passage of all seven checks, GPIO 010 and an actual 0.3025 s native clock.
- Move the two tall catalogue symbols' titles clear of COM/PD0; native SDF,
  save/reopen, ADI continuation and a new screenshot check passed.

G12 has an `installed_wheel_native_verified` candidate result. Each rebuilt
distribution requires its own artifact hashes and actual installed check.
G13 completed after specific user authorization: the 17-request file phase and
19-request runtime continuation shared a task, not a DSH session. Independent
SDF/firmware/time/GPIO checks and cleanup confirmed the response closure. Retain
the exploratory attempt and failed time-index checks; the corrected seven-check
mixed aggregate is native_verified, with runtime basis preserved per check.
The documented local supported scope is reference-aligned; arbitrary formats,
PCB and untested model behavior remain outside that claim. See
[Validation](docs/release/VALIDATION.md) and the [roadmap](docs/design/ROADMAP.md).

中文：0.2.0 在本机受支持范围完成参考能力对齐，保留课程 recipes、输入调理和未测扩展限制。真实 DSH 分文件 17 请求与运行续段 19 请求完成，具体外发已授权；SDF/固件/时钟/GPIO/清理独立核验。失败与索引纠正过程保留，混合验证总状态不冒称 runtime_verified；每次发行另绑定实际包哈希与安装报告。

## 0.1.1 — 2026-10-26

- Prepare a public Agent Skills distribution with English and Simplified Chinese READMEs, explicit dependencies and installation examples.
- Add license/compatibility/version metadata and a bundled skill license; keep a standard MIT `LICENSE`, an unofficial Chinese translation and upstream notices.
- Add public contribution, security, development, validation and publication documentation.
- Generate clean allowlist-based source trees, deterministic ZIPs and SHA-256 manifests, independently of private development evidence/history.
- Require an explicit desktop DSH location or normal CLI discovery instead of a developer-specific drive path.
- Declare PyYAML as a `dsh` extra and include project/upstream license files in Python distribution metadata.

Simulator control, source generation and observation algorithms retain the 0.1.0 behavior. This release does not bundle course designs, proprietary software or private raw evidence, and does not claim official-catalog certification.

中文：完善正式开源发行、双语说明、MIT 许可、标准 Skill 元数据、依赖和公共维护文档；使用白名单创建干净源码及校验清单。移除 DSH 的开发者专用磁盘路径回退，运行与观测算法保持既有行为。

## 0.1.0 — 2026-10-26

- Initial DSH skill and local Proteus 8.17 SP2 adapter for the three 8086 course templates.
- Protected course import, fresh NASM/MZ builds, waveform/LED observations and independent verification.
- Maintainer-recorded desktop baseline: 70 tests, eight simulation scenarios and a real DSH end-to-end task; scope described in [Validation](docs/release/VALIDATION.md).

中文：完成三个课程模板的 DSH Skill、构建、仿真观测和独立验证。完整原始实验材料保留在私有开发记录中。
