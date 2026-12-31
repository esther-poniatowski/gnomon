---
tags:
  - specification
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Design record
---
# Design record

> [!QUESTION] Goal: what must be written in each field of a design record, and when is each field required?

A design record holds one plan of acts, whose execution yields data or consequences: the protocol of an experiment on the target, the protocol of a run of a simulation of a model, a method that solves a task, or a scheme, a reusable way of deriving applied by the segments of derivations. The design is a construct, judged for its adequacy to its task before any execution. The reasons why a design is a record of its own are stated in the [decision on the design record](../adr/design-record.md). The procedure that assigns the values of a quantity stays apart, in the [target-system record](target-system.md), since it defines the quantity rather than plans an execution. ^design-record

A step and a rule must be named by descriptive identifiers, unique within the record, so that the guard of a mode of failure, a step or a rule, can be named in the entry of that mode. A mode of failure has no identifier. ^design-identifiers

| Specification | When it is required | Content | Examples |
| ------------- | ------------------- | ------- | -------- |
| Kind | always | `experiment` · `simulation-run` · `method` · `scheme` | a sweep of the coupling of a simulated lattice (simulation run); a stimulation protocol in slices of cortex (experiment); an algorithm that enumerates the fixed points of a network (method); the relaxation of a stable linear flow along its slowest mode (scheme) |
| Serves | for the kinds `experiment` and `simulation-run`; for a method or a scheme, when it solves the task of one problem | the identifier of the question or of the problem served by the design | `quest.nonreciprocal-active-matter.phase-exploration` |
| Task | always | one sentence that states what must be achieved by an execution | detect the phases of the lattice realization across the nonreciprocal coupling, at each system size |
| Applies when — the conditions of application | for the kind `scheme` | one entry per condition under which the [scheme of derivation](../epistemology/objects/derivation/segment-and-scheme.md) applies, each a grammatical expression or a named property | the operator is self-adjoint; a small parameter separates two time scales |
| Posits | when a posit is prescribed by a scheme | one entry per posit, with an identifier and the form or the relation assumed | the amplitude varies on a time scale slower than the period by a small parameter |
| Posits: id | in each entry | a descriptive identifier, unique within the record | `slow-scale` |
| Posits: statement | in each entry | the form or the relation assumed by the scheme | the amplitude varies on a slow time scale |
| Inputs | when objects not created by the design are taken by an execution | one entry per input, with a name and a description | the grid of control parameters; the initial states |
| Inputs: name | in each entry | the name of the input | grid of control parameters |
| Inputs: description | in each entry | the content of the input, in one phrase | the values of the nonreciprocal coupling, crossed with the system sizes |
| Steps | always | one entry per act, in the order of execution | draw the initial states, equilibrate, record, classify |
| Steps: id | in each entry | a descriptive identifier, unique within the record | `equilibrate` |
| Steps: act | in each entry | the act performed by the step | run the stochastic dynamics until relaxation, and discard the transient |
| Rules | when a choice is admitted or imposed by an execution | one entry per admissible move or decision | the reuse of seeds across sizes |
| Rules: id | in each entry | a descriptive identifier, unique within the record | `common-seeds` |
| Rules: rule | in each entry | the move or the decision admitted or imposed by the rule | runs at different sizes reuse the same seeds of the random generator |
| Output | always | the data or the consequences yielded by an execution; for a scheme, the effect of a successful application | per point of the grid and per run, the correlation matrices between species and the assigned phase |
| Stopping condition | for the kinds `experiment`, `simulation-run` and `method` | the condition under which an execution stops; such a condition must not be stated for a scheme, which is applied rather than executed | every point of the grid holds the planned number of runs |
| Failure modes | when a misleading output can be yielded by an execution | one entry per mode, with the step or the rule that guards against it | a transient read as a phase |
| Failure modes: mode | in each entry | the way in which an execution can mislead | a run recorded before relaxation is read as a distinct phase |
| Failure modes: guard | optional, in each entry | the identifier of the step or of the rule that detects or prevents the failure | `equilibrate` |
| Failure modes: situation | for a scheme, in each entry | the situation that announces the failure: at the boundary of the conditions of application, or where a posit fails | the gap between the two slowest rates closes |
| Failure modes: patch | for a scheme, in each entry | the change of the scheme required by the failure | keep every mode whose rate lies within the gap |
| Protocol | for the kinds `experiment` and `simulation-run` | the intervention, the control and the observation of the next three rows | — |
| Protocol: intervention | with a protocol | the quantity set by an execution, with its levels | the nonreciprocal coupling, varied over a grid, crossed with the system size |
| Protocol: control | with a protocol | the condition against which the effect of the intervention is read | the runs at zero nonreciprocal coupling |
| Protocol: observation | with a protocol | the observable recorded, with the key or the measurement procedure that yields it | the correlation matrix between species on the lattice |
