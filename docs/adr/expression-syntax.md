---
tags:
  - decision
status: accepted
created: 2026-09-24
revised: 2026-11-05
index: "[Architecture decisions](docs/adr/_index.md)"
aliases:
  - Expression syntax
---
# Surface syntax and parseable core for expressions

> [!QUESTION] Goal: in which language are the formulas of an inquiry record written, so that their operands can be resolved by a check and the formulas can be followed by a reader?

The laws, the derived quantities and the manifestations of an inquiry are stated in its record as expressions over declared symbols. The syntax of those expressions determines three properties at once:

- whether each operand can be resolved by a check;
- whether the operators required by the mathematics of a problem can be declared by that problem;
- whether the formula written by the author is legible.

## Decision

Formulas must be written by authors in an infix surface, which lies over an S-expression core. That surface is defined by a grammar, and the core is processed by a parser.

## Constraints that decide the syntax

- **Operands must resolve.** The `u` in a law is assumed by every check of the framework to resolve to the `u` declared by a record. Operands are left unresolved by a syntax that cannot be scanned for identifiers, so the guarantee that the framework exists to give is lost.
- **The operator set must be extensible by a problem.** For instance, `restrict` and `regions` are declared by the turbulence problem, and `community_jacobian` by the microbial problem. These names are not admitted by any fixed external vocabulary, so an operator must be treated by the syntax as a declared symbol rather than as a reserved word.
- **The content written by the author is mathematics.** The corpus is read by researchers who write infix notation and LaTeX, so the cost of writing each record is raised by a surface syntax that differs from both.

## Options weighed

| Option | Benefit | Reason it is not taken alone |
| ------ | ------------ | ------------------------- |
| LaTeX as the source | It is already written by authors, and renders directly in the notes | It encodes presentation, not structure: `\frac{a}{b}` and `a/b` are one quantity, `\mathbf{u}` carries no type, and whether `\alpha_i` and `\alpha_{i}` name one identifier cannot be decided by a scanner. Resolution, the property on which the framework depends, is therefore not supported by LaTeX. |
| SymPy expressions | A parser and a simplifier already exist | The semantics assume commutative algebra over numbers, so an index set, a constituent kind and `measures(Z)` have no counterpart. A large part of the corpus therefore receives no meaning from the parser. |
| MathML or OpenMath | Standardized, and extensible through content dictionaries that match the mechanism by which the operators of each problem are declared | Both standards serialize to XML: that format is not read by any consumer of the corpus, and cannot be written by hand inside a YAML record. |
| A proof assistant's term language | Full semantics, and mechanically checkable proofs | The inquiry must be formalized in the term language, and that step belongs to a later and separate undertaking, because an inquiry is specified by the framework without a proof of any of its claims. |
| An S-expression core under the infix surface | One grammar rule, a parser of a few lines, no reserved vocabulary, and free and bound variables readable from the structure | An S-expression is harder to read than infix notation, so the core stays under the surface written by authors. |

## Consequences

- The free indices of the expression that defines a quantity are read from its tree, so they are compared by a check with the declared signature, as stated in the [rule on free indices](../specification/expressions.md#^free-indices-form-signature). The comparison runs in one direction only, since the converse needs the result type of every operator.
- The operator set stays open: an operator is a head symbol, so the grammar need not be changed for a problem that declares a new one.
- The renderer stays separate from the parser, because each operator carries a LaTeX template from which the printed form is composed by a renderer, without any reading of the grammar.
- The grammar is implemented by the parser of the module `src/gnomon/expressions.py`. The tree of an expression is read by every check of that expression, so each binder delimits the scope of its own indices, and a text outside the grammar is reported once. The limit `->` and the scaling `~` also belong to the grammar, as two relations defined in the [specification of expressions](../specification/expressions.md#^limit-and-scaling).
