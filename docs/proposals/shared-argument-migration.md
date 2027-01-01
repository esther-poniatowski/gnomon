---
tags:
  - proposal
index: "[Proposals](docs/proposals/_index.md)"
aliases:
  - Migration to the shared argument format
---
# Migration to the shared argument format

Logismos now owns the shared format and checker for claims, inference steps and detailed derivations. Gnomon relates each proof to its inquiry goal. Obelos relates each reconstruction to its source. Both cite individual claims and steps by their logical targets. The maintainer approved independent ownership and a direct cutover of all maintained records. The [project task list](../../TODO.md) and the [closure record](#migration-closure) document completion.

The [derivation decision](../adr/derivation-record.md) records the adopted format. The sources below describe the starting point of the migration.

## Code and records

| Original source | Planned destination |
| --- | --- |
| [Derivation graph](../../src/gnomon/derivations/graph.py) | Extract the traversal of proof steps and segments, including the dependencies of a consequence. Gnomon records which inquiry question, obligation, law, or model operation the proof serves, when it has a target, using a logical target to the shared proof. The form of that inquiry record remains open. Both readers refer to one authored proof. |
| [Derivation checks](../../src/gnomon/derivations/checks.py) | Extract proof-local checks for dependency cycles, segment inputs, warrant prerequisites, slot bindings, and reachable consequences. Add explicit assumption scopes for induction and case analysis. Gnomon retains its rules for mandatory orientations, the declared kernel, and the registration of an inquiry result. The shared tool publishes diagnostic identifiers and uses Anagraphe for logical targets. |
| [Base schema](https://github.com/esther-poniatowski/gnomon/blob/0b3488cd3a6a8ac85ff9da19dd5a37e0025c4d9c/src/gnomon/data/schemas/derivation.v2.base.schema.yml), [bound contract](https://github.com/esther-poniatowski/gnomon/blob/0b3488cd3a6a8ac85ff9da19dd5a37e0025c4d9c/src/gnomon/data/schemas/derivation.v2.contract.schema.yml), [vocabularies](../../src/gnomon/data/vocabularies.yml), and [derivation registry](../../src/gnomon/data/registries/derivations.yml) | Extract definitions and registry entries for shared proof objects. The new owner publishes a base schema, bound contract, and authoring template in its namespace. The general argument format uses the same definitions for claims and inference steps. Gnomon keeps the inquiry contracts for questions, answers, and assessments. |
| [Workspace checks](../../src/gnomon/derivations/workspace.py), [itinerary checks](../../src/gnomon/itineraries.py), and [exposure computation](../../src/gnomon/exposure.py) | Gnomon checks that a law marked derived has a recorded descent or published origin, that a consequence naming a law agrees with its declared warrant, and that a cited design is a scheme. The itinerary checker verifies that an inquiry act names a derivation that accounts for its recorded output. Gnomon retains workspace symbol resolution and the assessment of proof obligations against questions. The exposure view reads proof dependencies through the shared reader and uses them to report which premises and open obligations affect an answer. |

## Documentation, assessments, and decisions

Review the [derivation specification](../specification/derivation.md), [theory of derivations](../epistemology/objects/derivation/_index.md), authoring guides, worked cases, and [derivation decision](../adr/derivation-record.md) before transferring the code. The argument tool should document the shared contract and illustrate its use. Gnomon should document how an inquiry uses that contract. Its authoring guide should link to the shared specification. Split mixed material by the subject it governs. The argument tool owns definitions and decisions about the shared format. Gnomon owns those about how a result serves an inquiry. Identify each affected clause in the decision record and preserve the decision history, with links from superseded decisions to their successors.

Each verdict stays in the record of the evaluator who issued it, outside the argument. The record names the evaluator and the revision of the claim or step assessed. It states the criterion, the verdict, and the grounds for that verdict. Two evaluators can disagree on the same step under the same criterion. Both assessments refer to the same step and retain their own verdicts. Gnomon owns inquiry assessments. Obelos owns study appraisals and peer-review judgments.

Share criteria only when they test the same property under the same conditions. Share verdict values only when they mean the same outcome under those criteria. Logismos defines its structural checks and publishes their diagnostics. Journal rubrics, severity grades, and recommendations belong to the review workflow. Consider a shared assessment format when both workflows need to exchange judgments with their attribution.

Preserve each cited test and its role in the reasoning. When a source offers a simulation in support of a premise, the reconstruction records that support and attributes it to the source. When a reviewer judges that the simulation covers a narrower regime, the appraisal holds that verdict. Apply this distinction to the tests of trial premises in existing derivations. Preserve the evidence, targets, and attribution of any verdict whose record format changes.

The [derivation decision](../adr/derivation-record.md#shared-argument-records) preserves the original binding and records its replacement. The [derivation specification](../specification/derivation.md) explains how to link the shared graph and proof to an inquiry. The [installation guide](../guide/installation.md) identifies the contracts to select. The [Obelos pilot](#compatibility-baseline) records the disposition of the two assessments.

## Release and adoption

| Stage | Change and acceptance gate |
| --- | --- |
| Compatibility baseline | Record the validation and inquiry results of the two worked Gnomon derivations under `gnomon:derivation@2`. Use the baseline below to compare the extracted checker and the Gnomon integration. |
| Shared release | Use the baseline to publish a checker and a matching schema registry under Logismos. Meet the [shared release criteria](#shared-release-criteria). Install Logismos in an environment without Gnomon and verify that it supplies the schemas. |
| Gnomon adoption | Once the shared release is available, pin the checker as a package dependency and select the matching schema source in Kleisis. Adapt [record discovery](../../src/gnomon/record_files.py), [schema loading](../../src/gnomon/schemas.py), [checker dispatch](../../src/gnomon/check.py), and typed references to use the shared contract. Test a converted workspace for reference resolution, derived laws, proof obligations, and exposure before switching the maintained records. |
| Obelos adoption | Once the shared release is available, pin its checker and schema source. In the Geonexus pilot, Kleisis supplies the Logismos schema from the pinned release. Ekphrasis creates each blank argument record from that schema before the author enters a claim. Pilot study appraisal and journal peer review. In the review round, trace a finding from a manuscript revision and source passage through a claim or step to the affected supports. Obelos owns the round, agreed scope, and recommendation. Verify that two reviewers can record different verdicts on the same step under the same criterion. Use `obelos:appraisal@1` for each evaluator. |
| Cutover of maintained records | Switch the binding, maintained records, typed references, and authoring entries together. Preserve record and unit identifiers where their meanings survive. For a change to `_schema` alone, use the [Anagraphe plan and apply mechanism](../guide/cli-reference.md#^cli-migrate) with a plan that explicitly names the shared contract in the consumer registry. Convert fields explicitly when their representation changes. Reconcile documentation and decision links, then verify both consumers against the shared release. Preserve earlier records in revision history. |

### Shared release criteria

1. **Brief claim and supports.** A claim with its stated conditions and typed evidence references is a complete brief entry. A reference can point to a derivation when the reasoning needs that detail. Enter the same claim and supports in the brief form and the current peer-review form. The brief form must require no additional mandatory fields from the reviewer.
2. **Empirical and numerical support.** Include a claim supported by a measurement or data analysis and a claim supported by a simulation. For each claim, cite the evidence and state the conditions under which the source offers support. In the Obelos pilot, verify that each support type selects the applicable review checks.
3. **Claims affected by a failed step.** Given a step that an evaluator or a structural check identifies as failing, follow the recorded links from that step to the dependent claims. For each affected claim, list the support paths lost and the paths still available. Test a claim that needs two premises jointly, a claim with a separate surviving support, and a claim whose reconstruction leaves the dependencies incomplete. A failed premise disables the joint support. A separate support survives when its recorded dependencies bypass the failed step. Flag incomplete reconstructions. The review form uses these results to list claims that lose recorded support. The reviewer confirms the effects on the claims and judges whether the remaining support suffices. The reviewer also judges contribution, novelty, and severity.
4. **Detailed proofs and open work.** Reconstruct [why the neural tangent kernel stays constant](https://arxiv.org/pdf/1806.07572v4#page=13) and the [Gaussian limit of a tensor program](https://arxiv.org/pdf/1910.12478v3#page=59). Include the [grokking timescale calculation](../../examples/grokking-delayed-generalization/derivation.yml) to exercise an approximation. Include an open derivation with no inquiry target. A reader judges mathematical validity and fidelity to the source. The checker reports a scope error when a step uses a premise from a sibling branch.

## Compatibility baseline

At revision `6d3d5d6` on 2026-12-18, Gnomon checked both worked proofs under `gnomon:derivation@2`. The schema validator, proof checker, and workspace checker reported no findings.

| Worked derivation | Behavior to preserve |
| --- | --- |
| [Grokking timescale](../../examples/grokking-delayed-generalization/derivation.yml) | The `scale-law` consequence resolves to the model law `representation_time`. The answer exposure traces both `scale-law` and `threshold-lemma` to controlled error within the regime of `slowest-dominates`, and reports the premise `quality-tracks-slow-mode` as unconfirmed. |
| [Nonnegative microbial abundances](../../examples/microbial-stable-coexistence/derivation.yml) | The `bound-law` consequence links to the background law `abundance_nonneg` through `serves`. Its dependencies include `invariance`, `no-crossing`, and `vanishing-rate`. The [feasibility answer](../../examples/microbial-stable-coexistence/answer.yml) cites the posited laws `produce`, `grow_resource` and `turnover` directly, so all three exposure entries come from its grounds. |

The [tests for derivation records](../../tests/test_gnomon/test_derivations.py) and [tests for answer exposure](../../tests/test_gnomon/test_exposure.py) passed all 66 cases. The run included 23 planted defects that produced their expected diagnostics.

Gnomon checked both examples with [Logismos `fc422cf`](https://github.com/esther-poniatowski/logismos/commit/fc422cf16516d722516fd8fe96cc67fd0db7cf10) and reported the same exposure entries, zero diagnostics and the same eight support-impact reports as the baseline.

In the Geonexus pilot, [Obelos `aaa89f2`](https://github.com/esther-poniatowski/obelos/commit/aaa89f22553b44b2d570e0226b936771b01858d0) accepted two reviews of the same invented manuscript under separate assignments, rounds and appraisals. Both reviewers applied `controlled-approximations` to `argument.pooling#drop-covariances`. The first recorded `met` and the second recorded `not-met`. Obelos rejected the two independent reviews when they shared one assignment.

Logismos traced the rejected step to exactly the two claims the second reviewer marked as weakened. Both `approximate-variance` and `unlimited-precision` lost their only recorded support.

Gnomon and Geonexus then tested [Logismos `faf1074`](https://github.com/esther-poniatowski/logismos/commit/faf1074644fd00828807ae6c968f65a11348eb68). Both Gnomon examples again matched the baseline, including all eight support-impact reports. Geonexus used [Obelos `3644d82`](https://github.com/esther-poniatowski/obelos/commit/3644d82212f6cfe565fb7cc906c3305a313166da).

- **Brief form.** For the same claim and cited support, the brief form required no extra substantive field. In Obsidian, the saved link opened the exact result in the graph-backed proof. Anagraphe accepted both proof formats.
- **Evidence.** Obelos accepted the matching criteria for measured and simulated results and rejected the two mismatches. Obelos also accepted the judgment that [Chizat and Bach, Theorem 3](https://proceedings.mlr.press/v125/chizat20a/chizat20a.pdf#page=7) assumes long-time limits, whereas Theorem 2 establishes convergence on bounded time intervals.
- **Failed step.** The CLI and the Geonexus review reader agreed when either joint premise failed. Both blocked the joint support, retained the independent support and marked the incomplete support as unresolved.
- **Proofs.** The initial NTK and Tensor Program reconstructions each had seven steps. Rejecting any step blocked the corresponding result. Logismos rejected a premise used outside its branch and retained the open goal without an inquiry target or a final result.

## Migration closure

At closure, Gnomon and Geonexus used the published schemas from [Logismos `836bf33`](https://github.com/esther-poniatowski/logismos/commit/836bf3329ce92296393e4b06d495c09dff5d78c0).

The two Gnomon examples preserved their result targets and exposure entries, and all eight support-impact reports matched the baseline.

The Geonexus review reader and CLI reported the same effects when either joint premise failed.

Obelos preserved both reviewers' verdicts under the same criterion.

Gnomon pins [Logismos `43acb9c`](https://github.com/esther-poniatowski/logismos/commit/43acb9cd68908c847725d56fb9085095b70d6004) in the files `pyproject.toml`, `environment.yml` and `config/kleisis.yml`.

Both examples preserved their result targets, proof dependencies and all 14 exposure entries without diagnostics.

All eight support-impact reports from the installed Logismos CLI matched the baseline exactly.

### Proof review

The review compared each step and its assumptions with the [published proofs](#shared-release-criteria). The reconstructions identify the arguments supplied during the review.

- **NTK.** The stopping argument bounds the induced direction at fixed output width before applying the induction hypothesis. The drift and kernel estimates give uniform convergence in probability over the training interval.
- **Tensor Program.** The affine CoreSet induction covers singular, noncentered Gaussian inputs. The fourth-moment estimate gives a summable probability bound for the first term in (62). A uniform estimate controls both Gaussian parameters in the second term. The independent Gaussian residual identifies the limit in the third term.

Logismos checks [hypothesis discharge](https://github.com/esther-poniatowski/logismos/blob/836bf3329ce92296393e4b06d495c09dff5d78c0/schemas/derivation.v1.schema.yml#L109) in both reconstructions. The NTK proof discharges one induction hypothesis. The Tensor Program proof discharges the moment and affine core hypotheses together.

The [premise tests](https://github.com/esther-poniatowski/logismos/blob/811055a17f7800f5d38c6e1b5aeccc66c8e48b9e/tests/test_proof_completeness.py) detected all 14 missing premises. The [tests for failed steps](https://github.com/esther-poniatowski/logismos/blob/811055a17f7800f5d38c6e1b5aeccc66c8e48b9e/tests/test_reconstructions.py) matched the expected losses for [13 neural tangent kernel steps](https://github.com/esther-poniatowski/logismos/blob/811055a17f7800f5d38c6e1b5aeccc66c8e48b9e/tests/fixtures/reconstructions/ntk/expected-losses.yml) and [21 Tensor Program steps](https://github.com/esther-poniatowski/logismos/blob/811055a17f7800f5d38c6e1b5aeccc66c8e48b9e/tests/fixtures/reconstructions/tensor/expected-losses.yml).
