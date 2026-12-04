# llm.asm: source review

Research date: November 28, 2026. Question: what can a learner in this course take from the repository, and does the course already teach it? Disposition: optional case-study material and failure-experiment examples inside existing outcomes (M6, M9, M10, M13). No milestone, criterion or estimate changed. Nothing was built or run.

## The repository

[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm), MIT-licensed, read at commit `e7d48837421d` (November 27, 2026) from a shallow clone. It is code with READMEs, not an article: four commits over three days, with no account of how it was written. Four projects:

| Project | What it is |
|---|---|
| `01-qwen3-inference` | Qwen3-0.6B inference as a 14 KB static Linux binary in x86-64 assembly, with no libc |
| `02-baremetal-os` | The same engine booting without an operating system |
| `03-minigpt-train` | A small GPT trainer in assembly, checked against PyTorch gradients |
| `04-ring1-kernel-surgeon` | A hypervisor (assembly and freestanding C) in which a fine-tuned 2B model proposes byte patches for kernel faults |

## What is worth learning

| Lesson | Where the repository shows it | Course connection |
|---|---|---|
| A quantized speedup reported without its quality cost. The headline “+18–36% faster than llama.cpp” uses the default `FAST_Q8=1` mode, which also quantizes activations to int8; llama.cpp's `Q8_0` keeps them in floating point. In the README's own table the like-for-like mode (`FAST_Q8=0`) is slower than llama.cpp at every thread count. | Top-level README benchmark table; `shared/matmul.asm`; `shared/threads.asm` (`quantize_x_q8_0` called only under `FAST_Q8=1`) | Already required: [M9 C9](../course/modules/efficient-inference.md#checkpoints) and its invalid-claim failure experiment. Added as a concrete case to critique |
| Choose the oracle before comparing. An independent reproducer compared the approximate mode against a float-activation reference, reported the divergence as a defect, then retracted it: the two paths compute different things by design. | [Issue #29](https://github.com/alesha-pro/llm.asm/issues/29) and its first comment | Already required: [M6 C3](../course/modules/model-inference.md#checkpoints) compares against a stated reference within a stated tolerance. Added as a failure experiment |
| A high cosine similarity does not keep greedy tokens identical. At cosine 0.9997 the reproducer matched 16 of 16 tokens, then 19 of 32, then 21 of 52 as the output grew. | Issue #29, section 6 | Same M6 C3 experiment |
| Decode on a CPU is limited by memory bandwidth, and more threads can be slower. The default of 32 threads gave 2.3 tok/s on a 16-thread CPU against about 95 with four. | [Issue #9](https://github.com/alesha-pro/llm.asm/issues/9); issue #29, sections 3 and 6 | Already required: M6 C4 bottleneck explanation and [M13 A3](../course/modules/core-foundations.md#m13--explain-the-machine-executing-a-program-2436h). Added as a predict-then-measure example in M6 |
| A benchmark result is tied to one machine. The reported decode advantage came out near parity (mean 1.05x) on a different CPU, and prefill was 3–9x slower than llama.cpp. | Issue #29, section 7 | Already required: M9 controlled-benchmark rules |
| An evaluation needs a trivial baseline. The surgeon reports 97.5% pass@1 against 16% for the untuned model, with no rule-based baseline. | `04-ring1-kernel-surgeon/README.md`; `dataset/scenarios_600.jsonl` | Already required: CS329Z baseline and scorer criteria in [M10.5](../course/modules/capstone.md#checkpoints). Added as a case to critique |
| Bound what a model may do: three allowed actions, a static check of the output, a policy check, execution in an isolated VM, and “halt” as the safe default. | `verifier/kvm_verifier.py`; `hv/surgeon.c` `validate_patch_bytes` | Already required: M3.2 validation, M5 S1 and M20 CU3. Nothing added |
| A program can run with no C library: raw system calls, threads from `clone` and `futex`, and no dynamic section. | `shared/syscalls.asm` (371 lines); `shared/threads.asm` | Optional example for M13 A4 |

## What was checked

| Claim | Check | Result |
|---|---|---|
| The default mode is faster than llama.cpp `Q8_0` | README table read; `shared/threads.asm` and `matmul.asm` headers read | The two engines do different arithmetic in that mode. With float activations the README's own figures are 7.18 against 16.63 tok/s on one thread and 98.50 against 105.08 on forty |
| “64/64 exact greedy tokens” for the default mode | Issue #29 | Reported for one prompt against PyTorch. Not reproduced against the NumPy reference past about 20 tokens. The reporter did not run the PyTorch comparison |
| Binary sizes, static linking, bare-metal boot, byte-identical output between the Linux and bare-metal builds, the trainer's loss curve | Issues #29 and [#13](https://github.com/alesha-pro/llm.asm/issues/13) | Confirmed by outside reproducers, apart from two stale figures in a sub-README |
| The surgeon's splits share no scenario family | `scenarios_600.jsonl` parsed locally | Confirmed: 47 train, 16 validation and 16 test families, no overlap |
| The surgeon's 97.5% reflects a hard task | Same file | Not supported. A five-line rule over the flag fields (`lock_held`, `irq_ctx`, `side_effect`, `stack_ok`, `obs_complete`, `cpl`, `extable`, `bug_warn`) predicts the action label for 600 of 600 scenarios. The reference patches are 17 distinct byte strings, all NOPs or `xor eax, eax`. Each scenario carries a `contract_hint` describing the expected outcome |
| The surgeon repairs kernel faults | README end-to-end section | Each repair skips or zeroes the faulting instruction in a test module written to fault. All runs are under nested virtualization in QEMU. No outside reproduction exists |

## Read it critically

- **Speed and quality are reported apart.** The speed table and the parity figures use different prompts and lengths, and the mode that matches the reference is not the mode that wins the benchmark.
- **The comparison is narrow.** One model, one host, 34 prompt tokens and 64 generated tokens, three runs. Prefill is excluded from the headline.
- **The surgeon's task is templated.** The label is a function of fields the prompt contains, so the fine-tuning result shows that a model can learn a lookup, not that it can diagnose a kernel.
- **Skipping a faulting instruction is not a fix.** The system keeps the guest running after a fault whose cause is still present.
- **There is no account of method.** The repository does not say how 17,000 lines of assembly were produced in its first commit, so it teaches nothing about workflow.
- **What reproduces is real.** The engine runs, the sizes are exact and the bare-metal build matches the Linux build byte for byte.

## Running it

It needs x86-64 Linux with AVX2, FMA and F16C, `nasm`, and a 614 MiB weight export; the bare-metal and hypervisor projects need QEMU with KVM, and the hypervisor needs an AMD host with nested virtualization. It does not run on an ARM Mac. A two-hour exploration, once M6 C4 is reached and a suitable host is authorized: predict, then measure both build modes against `scripts/verify_ref.py` on three prompts of increasing length.

## Sources read

The four READMEs and `04-ring1-kernel-surgeon/ARCHITECTURE.md`; the headers of `shared/matmul.asm` and `shared/threads.asm`; `scripts/verify_ref.py` (first 60 lines); `verifier/kvm_verifier.py` and `hv/surgeon.c` (structure only); `dataset/scenarios_600.jsonl` (parsed in full); issues #9, #13 and #29 and the issue list. Not read: the remaining assembly, the bare-metal and hypervisor boot code, the training scripts and the open pull requests.
