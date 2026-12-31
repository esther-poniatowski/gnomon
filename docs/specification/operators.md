---
tags:
  - specification
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Operator record
---
# Operator record

> [!QUESTION] Goal: what must be written in each field of the operator record of a problem, and when is each field required?

The operators added by a problem must be declared in one file per problem, filled from the template `src/gnomon/data/templates/operators.yml`. The target system of the problem is named in that file, and the sets over which the operators are typed can be reached from that system.

| Specification | When it is required | Form | Examples |
| ------------- | ------------------- | ---- | -------- |
| Base scales | when a scale named in a dimensional formula of the problem is not measured by any base dimension of the package | one entry per base scale, with a symbol unique among the [base dimensions](../../src/gnomon/data/registries/dimensions.yml) and a name, as stated in the [decision on the dimensional formula](../adr/dimensional-formula.md) | the scale of the parameters, `W`, and the scale of the loss, `E`, of a learning system |
| Base scales: symbol | in each entry | an identifier unique among the base dimensions and the base scales | `W` |
| Base scales: name | in each entry | the quantity whose scale is measured by the base scale | "the scale of the parameters" |
| Operators | when an operator beyond the canonical set is used in a formula of any record of the problem | one entry per operator | the restriction of a field to a region; the Jacobian of a community at equilibrium; the empirical neural tangent kernel |
| Operators: name | with every operator | the result computed by the operator, in words and with no symbol or formula | "the restriction of a field to a region" |
| Operators: symbol | with every operator | an identifier, unique across the problem and distinct from every declared quantity | `restrict`, `community_jacobian`, `ntk` |
| Operators: kind | when the operator binds indices | `binder` · `map` · `relation` · `set` · `constant`; `binder` for an operator written `op_{indices}(…)`, consuming its bound indices | `binder` for the sequence of the transitions over the subsystems |
| Operators: for any (type variables of the operator) | when the operator is general over the sets on which it acts | the type variables that may be named in its signature and values, so that a general operator is typed once for all its call sites | `[S]` for an adjoint, typed `maps(S, S)` to `maps(S, S)`; `[S, n]` for an inner product of two vectors |
| Operators: signature | with every operator | the set expression of each argument, in order | `["maps(Om, pow(reals, 3))"]` |
| Operators: values | with every operator | the set expression in which its result lies | `"maps(Om, reals)"`; `reals` |
| Operators: dimension | when a law that uses the operator must be checked for homogeneity | `preserve` · `product` · `derivative` · `second-derivative` · `derivative-at` · `pure` · `pure-argument` · `statement` · `connective` · `unchecked`; the laws that use an operator without a stated dimension stay unchecked, and are reported when a formula is declared in the problem, whereas the check is waived without a report by the value `unchecked` | `pure-argument` for an exponential; `statement` for a predicate on a field |

- **One operator vocabulary is shared by the records of one problem.** The same operator file is read by every record of a problem. One set of operators is therefore used by a phenomenon, its target and its questions, and an operator declared by one record must not be redeclared by its siblings. An operator is typed over sets that may be declared by any record of the problem. The operator file is therefore read against the *whole problem*. ^one-operator-file

- **The mathematics added by a problem must be declared in its operator record.** This record lists the operators used by the records of the problem beyond the canonical set. These local operators resolve only within that problem. The restriction of a field to a region, or the Jacobian of a community at equilibrium, belongs to the *problem* that uses it. Only the operators that can be assumed by every inquiry are therefore held in the canonical set. ^local-operators
