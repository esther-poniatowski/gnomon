---
tags:
  - specification
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Problem record
  - Specifying the problem
---
# Problem record

> [!QUESTION] Goal: what must be written in each field of a problem record, and when is each field required?

The problem record states one [epistemic problem](../epistemology/objects/problem/epistemic-problem.md): a demand that a result be found, with the constraints that a result must satisfy to count as a solution [nickles1981]. The [difference between a problem and a question](../epistemology/objects/problem/epistemic-problem.md#^problem-vs-question) is also stated in the theory of epistemic problems. When a problem record exists, each question serving the problem must name it in its field `addresses`.

| Specification | When it is required | Options or frame | Examples | Source |
| ------------- | ------------------- | ---------------- | -------- | ------ |
| Statement | always | "[the result sought], [the obstacle to obtaining it]", as a reading | "overparameterized networks fit their training data long before they generalize, and no account states what produces the delay" | — |
| Status | always | posed · refined, the [stages](../epistemology/objects/problem/epistemic-problem.md#^problem-stages) of a problem before it ends; solved · dissolved · abandoned, the [outcomes](../epistemology/objects/problem/epistemic-problem.md#^problem-outcomes) that end it | `posed`, for a problem whose constraints have not changed since its statement | — |
| Kind | always | empirical, when the problem concerns the objects of a domain · conceptual, when it concerns the consistency of a theory or its fit with other theories | the delay before generalization (empirical); two accounts of representation that assign incompatible roles to one quantity (conceptual) | [laudan1977]; [senses of problem](../epistemology/objects/problem/epistemic-problem.md) |
| Demand | always | "[the result required of a solution]" | an account that names the determinants of the delay and derives its duration from them | [nickles1981] |
| Result type | always | the type of result of the demand, one of the rows of the [demand table](../epistemology/objects/problem/problem-types.md): phenomenon · consequence · target-claim · model · explanation · classification · concept · measurement-procedure · design · knowledge-state-change · inter-theory-relation | `explanation`, for an account of the delay | [nickles1981] |
| Request | always | one · all · over-a-parameter · decision, as defined under the [request of a demand](../epistemology/objects/problem/epistemic-problem.md#^request-values) | `one`, when one account suffices | [belnap1976] |
| Associated question | when the associated question of the problem is stated in a question record | the identifier of that question record, whose request must equal the request of the problem | the question why the network generalizes late | — |
| Constraints | when the solutions are delimited by a condition beyond the demand | per constraint, a name, the condition that a solution must satisfy, and the source that imposes it: a result, an admitted law or a publication | a solution must derive the delay from the admitted training laws; a solution must separate delayed generalization from persistent memorization | [nickles1981] |
| Explicanda | when a term is used in the statement before its sense is fixed by any record | per term, the term as used and a pointer to the data, the result or the publication that fixes its use | "generalization", pointing to the threshold on the test loss | [carnap1950_logical] |
| Sources | when the problem is raised by an existing note, publication, model, data set or anomaly | per source, a pointer that imports no content and assigns no epistemic kind | a section of a research note that states the unresolved demand | — |
| Significance | when other work would be changed by a solution | the consequences of a solution for other work | whether the time to generalize can be predicted from the early training | — |
| Knowledge obstacles | when the [knowledge about the associated question](../epistemology/objects/problem/problem-types.md) stands in the way of a solution | per obstacle, its value — open gap · unassessed candidates · conflict · unwarranted claim · ill-defined terms · unsound presupposition — and the records or the publications that establish it; the obstacles shown by the records (an open gap, unassessed candidates, an unsound presupposition) are computed by the command `gnomon views` and need not be stated, and a stated obstacle contradicted by the records is reported | unassessed candidates, pointing to the one proposed account of the delay | [wisniewski1995]; [laudan1977] |
| Answerability obstacles | when a condition of answerability of the associated question is refuted | per obstacle, the condition — definiteness · answer type · discrimination · access · bridging · representation —, its refutation — outright · lack of means — and the records or the publications that establish it | access refuted for lack of means, when no algorithm considered enumerates the fixed points in the available time | — |

- **A constraint must carry its source, so that the constraint can be checked.** A constraint excludes some candidate solutions before any of them is proposed. A constraint drawn from an admitted law is checked against the [background record](../epistemology/objects/knowledge/background.md) in which the law is admitted. A constraint drawn from a publication is checked against that publication. Constraints derived from background laws are added by the activity `constraint-specification`, typed among the [problem-posing activities](../epistemology/processes/activities/problem-posing.md). ^constraint-source

- **An explicandum names a term still to be made exact by the inquiry.** A problem is often stated in terms whose sense is fixed only by their use, such as "generalization" or "representation". Such a term is kept in the record with a pointer to that use. The explicandum is replaced by an exact concept in a later record, as an explicandum is replaced by an explicatum in an explication [carnap1950_logical]. *Example*: the explicandum "representation geometry" is replaced by a kernel over the inputs, declared in a phenomenon at commitment `specified`. ^explicanda

- **The status of a problem records its stage, then how it ends.** The field `status` starts at `posed`, takes `refined` once constraints are added or revised, and ends at `solved`, `dissolved` or `abandoned`, the three outcomes defined under [how a problem ends](../epistemology/objects/problem/epistemic-problem.md#^problem-outcomes).

- **[The existence of a problem](../epistemology/objects/problem/epistemic-problem.md#^problem-existence) is made checkable over the records by a typed demand.** Over the records of an inquiry, the problem exists when its [demand is not met](../epistemology/objects/problem/epistemic-problem.md#^demand-met), as shown by the attitudes of the answers, the maturities of the construct records and the dispositions of the assessments, and when the negation of a presupposition of $Q_\pi$ is not stated by any accepted answer. The unmet demand is also a condition of [the gap](../epistemology/objects/problem/epistemic-problem.md#^gap).

- **Each obstacle not shown by the records must be stated in the problem record, so that the whole diagnosis can be found there.** Three obstacles can be read from the records: an open gap, unassessed candidates and an unsound presupposition. These three need not be stated, because they are computed by the command `gnomon views`. A stated obstacle contradicted by the records is reported by the check. The answerability obstacles are not yet compared by a check with the states of the conditions of the associated question, held in the field `answerability` of the question record. ^stated-obstacles
- **Most [knowledge obstacles](../epistemology/objects/problem/problem-types.md) can be read from the records.** Over the records of an inquiry, an open gap is the absence of any accepted answer and of any proposed answer that gives a direct answer of $Q_\pi$. Unassessed candidates are proposed answers with none accepted. An unwarranted claim is an accepted answer whose support is weaker than the demand. Ill-defined terms are explicanda whose definiteness is not established; a specified record of the term is necessary for its definiteness, not sufficient.

- **A conflict with a publication must be asserted.** Because the literature is not read by any check, a conflict between a record and a publication must be stated by the researcher, with pointers to both.

> [!WARNING] Unread knowledge obstacles
> The status `solved` is compared by a check with the [demand met](../epistemology/objects/problem/epistemic-problem.md#^demand-met) shown by the records, and the status `dissolved` with an accepted corrective answer to the associated question, which denies one of its presuppositions. Among the knowledge obstacles, only the three shown by the records are read by the check; an unwarranted claim and ill-defined terms are not yet read. Whether ill-defined terms can be read from the records is still to be decided, under the goal `problem-record` of the [project goals](../../TODO.md).
>
> When the demanded result is of a [construct type](../epistemology/objects/status/epistemic-objects.md#^accepted-objects), such as a model or a concept, the [demand is met](../epistemology/objects/problem/epistemic-problem.md#^demand-met) by the stabilized record of the construct and a satisfied assessment of it against the constraints. For a construct, the verdict on each constraint is held in an [assessment record](assessment.md), so the status `solved` is read by the check for the constructs held by a record kind.
>
> Under the request `decision`, the demand is met once every candidate is settled in view of its assessment. For candidate answers, the attitude of each answer and the disposition of each assessment are held in the records, so the status `solved` is read by the check under this request too. Candidate constructs share the limit stated above.

*Example*: the [problem of delayed generalization](../../examples/grokking-delayed-generalization/problem.yml) is an empirical problem, with two constraints and one explicandum, and is named by its question in the field `addresses`.

---
## Sources

Marks follow the [legend of reading marks](../../CONTRIBUTING.md#^reading-marks).

- [belnap1976] ◐ [Belnap & Steel, *The Logic of Questions and Answers*, Yale University Press, 1976](https://catalogue.bnf.fr/ark:/12148/cb353871722); the subject of a question and its request, fixing the number and the completeness of the answers selected
- [carnap1950_logical] ◐ Carnap, *Logical Foundations of Probability*, University of Chicago Press, 1950, ch. 1; explicandum, explicatum and the four requirements on an explication, checked through the [Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/carnap/)
- [laudan1977] ◐ [Laudan, *Progress and Its Problems: Towards a Theory of Scientific Growth*, University of California Press, 1977](https://www.ucpress.edu/books/progress-and-its-problems/paper); the distinction between empirical and conceptual problems, checked through secondary sources
- [nickles1981] ◐ [Nickles, "What is a problem that we may solve it?", *Synthese* 47(1), 85–118, 1981](https://doi.org/10.1007/BF01064267); pp. 109–112, a problem as constraints together with a demand, checked through a scanned copy of poor quality
- [wisniewski1995] ◐ [Wiśniewski, *The Posing of Questions: Logical Foundations of Erotetic Inferences*, Kluwer, 1995](https://doi.org/10.1007/978-94-015-8406-7), ch. 5 on the evocation of questions; both definitions, evocation and erotetic implication, checked through [Wiśniewski, "Erotetic logic and explanation by abnormic hypotheses"](https://www.bu.edu/wcp/Papers/Logi/LogiWisn.htm)
