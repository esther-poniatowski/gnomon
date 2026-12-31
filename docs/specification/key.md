---
tags:
  - specification
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Key record
---
# Key record

> [!QUESTION] Goal: what must be written in each field of a key record, and when is each field required?

A key states one map between the two sides of a binding: an observation operator, a map of units, a map of aggregation, or a qualitative abstraction. The same observation operator or the same map of units can be used by several bindings, so a key is a record of its own, referenced in those bindings by identifier and version. A key carries a version because a measurement outcome is itself inferred through a model, which can be revised [tal2013] [parker2017]. ^key-record

| Specification | When it is required | Content | Examples |
| ------------- | ------------------- | ------- | -------- |
| Kind | always | one of the [kinds of a key](../epistemology/objects/answer/model-and-binding.md#^key-kinds): `observation-operator` · `unit-map` · `aggregation-map` · `qualitative-abstraction` | the forward model from population rates to a local field potential (observation operator); the conversion of the dimensionless time of a model to seconds (unit map) |
| Domain and codomain | always | the two sides connected by the key, that of the model and that of the target, each as a set expression or a type | from the rates of two populations to one potential; from trajectories to the labels `oscillating` and `silent` |
| Expression | always | an expression over the symbols of its domain, or a pointer to the procedure that computes the map | the mean over the neurons of a population; a threshold on the power in the gamma band |
| Version | always | a version identifier | version 1 |

---
## Sources

Marks follow the [legend of reading marks](../../CONTRIBUTING.md#^reading-marks).

- [parker2017] ◐ Parker, "Computer simulation, measurement, and data assimilation", *British Journal for the Philosophy of Science* 68(1), 273–304, 2017
- [tal2013] ◐ [Tal, "Old and new problems in philosophy of measurement", *Philosophy Compass* 8(12), 1159–1173, 2013](https://doi.org/10.1111/phc3.12089)
