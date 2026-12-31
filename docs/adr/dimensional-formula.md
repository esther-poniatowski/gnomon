---
tags:
  - decision
status: accepted
created: 2026-11-04
revised: 2026-11-05
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Dimensional formula
  - Dimensional formula of a quantity
---
# Dimensional formula of a quantity

> [!QUESTION] Goal: where is the dimension of a quantity stated in a record, so that the dimensional homogeneity of a law can be tested by a check?

The dimensionality of a quantity is held by its value set, and its indexing by its signature. Its [dimension](../epistemology/vocabulary/quantities/dimension.md) in the sense of dimensional analysis is the change of its numerical value when the units of the base quantities are rescaled. That dimension was not stated in any field. Therefore, the dimensional homogeneity of a law could not be tested by a check, and for a move warranted by the Π-theorem, no formula could be cited in support of its warrant.

## Decision

**The dimensional formula of a quantity may be stated.** The formula is a monomial over base dimensions, such as `M L T^-2`, or `1` for a pure number, and it is held by the optional attribute `dimensional_formula` of the quantity. A fractional exponent must be written in parentheses, as in `T^(1/2)`, so that the formula is read as in the expression syntax. The attribute applies to parameters, variables, observables and the features of a manifestation alike. The formula may also be stated on an index set, for the coordinate collected by that set, such as `L` for a spatial domain or `T` for a time axis; amended on 2026-11-04, and on 2026-11-05 for the features.

**The base dimensions come from two sources.** The seven base dimensions of the International System of Quantities are declared by the package data. Further **base scales** may be declared by a problem, such as the scale of the parameters and the scale of the loss of a learning system. These base scales are declared in the operator record of the problem, next to the operators added to the canonical set.

**The combination of dimensions is stated for each operator.** In the operator registry, each operator has one of the following rules of dimension:

- a product adds the exponents of its factors, and a quotient subtracts them;
- a power multiplies the exponents by its exponent, and that exponent must be a pure number;
- a derivative divides the dimension of its argument by the dimension of its variable, which may be an index set; a gradient and a divergence divide by the dimension of the coordinates named in them, and a Laplacian by its square; a Jacobian divides by the dimension of its coordinates, and its point of evaluation must share that dimension;
- an operator declared by a problem with the rule `pure-argument`, such as an exponential, a logarithm or a trigonometric function, requires a pure argument; no such operator belongs to the canonical set;
- a sum and a difference require that their terms share one formula, and a minimum, a maximum, a mean or a sum over bound indices preserves the formula of its body;
- a connective, `and`, `or`, `not`, `implies`, `forall` or `exists`, takes statements and yields a statement; a relation, such as `depends_on`, yields a statement, and each of its arguments is checked on its own; a membership `x in S` states the type of `x` and compares no formulas;
- a scaling `S ~ r^z` compares no formulas, since its prefactor may carry any formula, so it is counted as checked;
- a limit `m -> v` compares its two sides as an equation does;
- the number zero is homogeneous with every formula, so an equation such as `mean_{x}(p) = 0` is homogeneous.

**Homogeneity is tested by a check.** The terms of a sum, and the two sides of an equation, must share one dimensional formula, as required by the [dimensional homogeneity](../epistemology/vocabulary/quantities/dimension.md#^dimensional-homogeneity) of a law. The formula of each expression is computed by a tool under the declared rules, as allowed by the [admitted computations](no-run-time-inference.md#^admitted-computation). The fields read by the check are all those listed in the [registry of dimensions](../../src/gnomon/data/registries/dimensions.yml) as holding a statement: the laws and their ranges, the conditions of the quantities, the constraints of the external systems, the criteria and the manifestations of a phenomenon, and the regimes and bounds of an operation. A statement naming a quantity without a dimensional formula, or an operator without a rule, is left unchecked. That gap is reported with its cause in a problem that declares a formula for at least one quantity, index set or feature, so that no report is produced for a problem that does not use dimensional analysis. The rule `unchecked` is a declared waiver, and its operator is not reported.

**The formulas that cannot hold together are reported by a check.** A malformed formula is reported where it is declared, a symbol given two formulas by two records seen together is reported, and a base scale of a problem that takes the symbol of a base dimension of the package is reported. Amended on 2026-11-05: the fields read, the report of the operators without a rule, the rules of the connectives and the relations, and the reports of conflicting formulas and colliding bases. Amended again on 2026-11-05: the rules of the relations `~` and `->`.

## Limits of the attribute

- **One formula per quantity.** A monomial assumes that every component of a quantity shares one dimension. A vector of mixed dimension, such as a point of phase space or the parameters of layers of different scales, has no single formula, and is left without one in the record.
- **No formula that depends on an index.** A moment of order $p$ of a velocity increment has the formula $(L T^{-1})^p$. A formula of this form cannot be stated as a monomial, so no formula is declared for such a quantity, and the statements naming it stay unchecked.
- **The indices bound by a binder are not read by any rule.** An integral or a transform multiplies the formula of its body by the formula of its variable, so this product cannot be stated by the rules of the registry; the transform `ft` is therefore waived as `unchecked`, and no integral belongs to the canonical set.

## Constraints that decide the attribute

- **The word "dimension" has three senses.** In machine learning, the word names dimensionality, already stated by the value set of a quantity. An attribute named `dimension` would be read in that sense.
- **Dimensional reasoning reaches beyond physics.** Independent base scales can still be declared by a problem whose quantities carry no physical unit, so the base dimensions cannot be fixed by the package alone.
- **The computation must follow a declared rule.** In a homogeneity check, authored formulas are read and the rules of the operator registry are applied, so no rule of dimension may be inferred from the meaning of an operator.

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------- | ---------------------------- |
| An attribute named `dimension` | The name follows the usage of dimensional analysis | The name collides with dimensionality, its common sense in machine learning |
| Units in place of dimensions, such as `kg m s^-2` | A unit fixes the numerical values as well as their transformation | A model often has no chosen unit, and homogeneity depends on the dimension alone, so a unit would demand a choice not needed by the claim |
| A required attribute on every quantity | Every law is checked | Many quantities, such as counts and indices, are pure numbers by construction, and a value not considered by the author would be forced by the requirement |
| The seven base dimensions only | One canonical set, with no declaration per problem | The quantities of a learning system or of a formal model have base scales that are not physical |
| Gradient, divergence and Laplacian over an implicit domain | `grad(u)` stays short | The variable of differentiation is unstated, so for a field over space and time the formula to divide by cannot be chosen by a rule; amended on 2026-11-04 by naming the coordinates as a second argument |
| No formula on index sets | The attribute stays on quantities alone | A derivative along a time axis or a spatial domain stays undecided, so the evolution laws of a field are never checked; added on 2026-11-04 |
| No attribute | No change to the records | Homogeneity is not tested by any check, and no formula is cited by a move warranted by the Π-theorem |

## Consequences

- The optional attribute `dimensional_formula` is added to the specification of a quantity, and to the schemas of the records that declare quantities. In those schemas, the attribute carries the grammar of a monomial, as a pattern applied by the validation of a record.
- The base dimensions are added to the package data, and the base scales of a problem to its operator record.
- A rule of dimension is added to the operator registry for each operator.
- A homogeneity check, tested on planted laws that fail it, is added to the checks, together with a report of the laws left unchecked in a problem that declares formulas.
- A formula may be declared for an index set, so that a derivative along an index, such as a time derivative, is checked; in a problem that declares formulas, a derivative along an index without one is reported as a gap.
- For a move of a [derivation record](derivation-record.md) warranted by the Π-theorem, the property that makes the warrant apply is cited as a magnitude interpretation whose grounds name the quantities whose formulas are used by the theorem.
