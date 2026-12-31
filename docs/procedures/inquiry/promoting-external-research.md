---
tags:
  - procedure
index: "[Procedures of an inquiry](docs/procedures/inquiry/_index.md)"
aliases:
  - Promoting selected external research
---
# Promoting selected external research

> [!QUESTION] Goal: when is part of an external source turned into a Gnomon record during an inquiry, and where does the selected unit belong?

Keep a source external when only a pointer is needed in Gnomon. Promote only the smallest unit required by the active question or chosen act. The internal fields of a source can also be required by a check, because of an authored identifier, commitment or epistemic aim. ^selective-promotion

The sources of a current record stay external when that record is repaired. When source structure is required by the inquiry, select the smallest required content. Classify that content. Then place it in its owning record and retain its immediate source pointer.

## Classify the selected unit

Classify the content rather than its source format. A data set can identify a phenomenon without being that phenomenon. A model file can remain external until its system must be structured by the researcher. The researcher must choose the class. The fields admitted by the selected record contract are presented by the tool Ekphrasis, and the saved record is validated by the tool Gnomon. The class is chosen by neither tool. ^external-unit-classification

| Decision question | Classification | Gnomon home |
| --- | --- | --- |
| Does the unit delimit the particular system or the class of systems studied? | target system | a [target-system record](../../specification/target-system.md) |
| Does the unit state an unmet demand for a result, together with constraints that a satisfactory result must meet? | problem | a [problem record](../../specification/problem.md) |
| Does the unit ask for a typed answer? | question | a [question record](../../specification/question.md) |
| Does the unit state a target-system behavior at issue in the question? | phenomenon | a [phenomenon record](../../specification/phenomenon.md) |
| Does the unit state a system studied as a stand-in for the target? | model | a [model record](../../specification/model.md) |
| Is the unit admitted by the inquiry before the answer is sought, as a dependence among declared target quantities? | admitted law | the `laws` block of a [background record](../../specification/background.md) |
| Does the unit state a dependence among quantities of a stand-in system? | model law | the `laws` block of the owning model record |
| Does the unit state a typed claim that responds to one recorded atomic question? | answer | an [answer record](../../specification/answer.md) |

A unit can have both a content classification and a role among the grounds of an answer. Author the content once and reference its identifier from the answer. In particular, a ground that licenses the step to the answer claim is marked by the role `warrant`, as specified for the [grounds of an answer](../../specification/answer.md#^answer-elements). By contrast, the support mode of a law is given in the field `laws[].warrant`, as stated in the [background specification](../../specification/background.md).

Keep a unit external unless a listed class applies or its content is owned by an existing record.

## Place the classified unit

Place the classified unit according to whether its Gnomon home already exists:

| Selected source unit | Gnomon home | Operation |
| --- | --- | --- |
| a unit classified as a standalone record kind not yet present | the first record of that kind | run the command *Create instance*, or add its sparse record with the CLI option `--with` |
| a unit classified as a record kind already present | another record of that kind | run the command *Create instance* with a distinct filename |
| a law admitted before the inquiry or proposed by a model | the `laws` block of its background or model record | add the owning record only when it does not yet exist |
| content used as a datum, warrant, condition, assumption, idealization or criterion | the record or nested unit that owns the content | reference that owner from the answer field `grounds` instead of copying the content into the ground |
| a unit already held by a Gnomon record | the existing record | reference its identifier instead of creating a copy |

Fill only the selected content. No conversion rule is imposed by the number of sources and units. Several units can be supplied by one source, and one unit can draw on several sources.

## Retain the source pointer

Record at least one immediate originating source in the field owned by the promoted unit. Multiple origins may be retained in a field that accepts lists. One origin is accepted for a law, in its field `origin`. The support and the descent of the law, which are not additional origins, are stated in the fields `rests_on`, `requires` and `warrant` of the law. ^promoted-source-relations

| Promoted unit | Pointer destination | Boundary |
| --- | --- | --- |
| target system | `identification.pointers` of the target-system record | the source must fix the system or class denoted by the record |
| problem | `sources` of the problem record | no source content is imported by the pointer |
| question | `sources` of the question record | no source content is imported by the pointer |
| phenomenon | `identification.pointers` of the phenomenon record | the source must report or fix the behavior denoted by the record |
| model | `sources` of the model record | the pointer names the source of the selected model; ancestry is recorded in the field `derives_from`, and support in the field `operations[].rests_on` |
| admitted law | `laws[].origin` of the background record | the pointer names the immediate source of the law, not its warrant |
| model law | `laws[].origin` of the model record | the pointer names the immediate source of the law, not its warrant |
| answer | `sources` of the answer record | the pointer names the source of the selected answer; the fields `support` and `route.pointer` remain independent |

A promoted law may serve as a warrant. An argued binding pair held by a Gnomon record may also serve as one. In both cases, the identifier of the law or pair must be referenced in the answer, while the source pointer must remain with the owning record. A source placed in the field `identification.pointers` must fix the referent. Otherwise, keep the source external unless another row applies.
