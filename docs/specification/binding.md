---
tags:
  - specification
index: "[Specification](docs/specification/_index.md)"
aliases:
  - Binding record
---
# Binding record

> [!QUESTION] Goal: what must be written in each field of a binding record, and when is each field required?

A binding records the surrogative inferences licensed by its asserter from a model to its target, as stated in the [theory of the binding](../epistemology/objects/answer/model-and-binding.md). Each pair states one respect in which a feature is imputed to the target, and at a quantitative grain the structural discrepancy states how far the model departs from the target in that respect. For the computed pairs, these are the respects and the degrees of the similarity asserted by the binding, chosen for a purpose [giere2004] [weisberg2013]. How closely the imputed feature must match the data is then stated by the tolerance of each question that uses the binding. ^binding-record

| Specification | When it is required | Content | Examples |
| ------------- | ------------------- | ------- | -------- |
| Model — the model in use | always | the identifier of one model record | the rate model of an excitatory and an inhibitory population |
| Target — the denotation of the phenomenon, and the level at which the model is compared | always | the identifier of one phenomenon, and the target level: `phenomenon`, when the model is compared with the observables estimated by the phenomenon; `data`, when it is compared with a version of the data through an observation operator | the gamma oscillations of the network (phenomenon); the recorded local field potentials, version 3 (data) |
| Asserter — the agent who licenses the inferences | always | a person, a group or a publication | the authors of the answer; the publication in which the model was proposed |
| Feature pairs | always | per pair, a feature exemplified by the model and the feature of the target to which it is imputed, typed by one of the [pair types](../epistemology/objects/answer/model-and-binding.md#^pair-types): `quantity` · `pattern` · `regime` · `invariance-class` · `modal-profile` · `component`; the [mode](../epistemology/objects/answer/model-and-binding.md#^pair-modes) of the pair, `computed` or `argued`; and, for a computed pair, the key that carries the one onto the other | the model frequency and the peak of the measured spectrum (quantity); the oscillating regime of the model and the synchronous regime of the network (regime); the scaling exponents shared by a universality class (invariance class) |
| Condition pairs | when a condition of the model is set to stand for a condition of the target | per pair, a condition of the model, the condition of the target for which it stands, and the key; a parameter fitted to the data must be marked as a *calibration parameter* | the external drive of the model and the stimulus contrast; the coupling strength (calibration parameter) |
| Domain of comparison | always | the conditions of the target over which the pairs are asserted, each region marked as *interpolation*, within the range of the calibration data, or *extrapolation*, outside it | contrasts from 10 % to 80 % (interpolation); a contrast of 100 % (extrapolation) |
| Structural discrepancy | when the grain is quantitative | the model of the systematic difference between the output of the model at its best parameters and the value of the target, or a stated bound on it [kennedyohagan2001]; a discrepancy model fitted to data counts as calibration on those data, and must be recorded in the calibration provenance | a Gaussian process over the contrast; a bound of 5 Hz on the frequency |
| Calibration provenance | when a pair carries a calibration parameter | per calibration parameter, the version of the data to which it was fitted, the method of fitting, for a Bayesian calibration the prior fixed before those data, and whether the parameter is identifiable under the structural discrepancy [brynjarsdottir2014] | the coupling strength, fitted by least squares to the session of day 1, not identifiable apart from the discrepancy |
| Rival | for a Bayesian calibration | another binding of the same target, or `complement`, against which the [ratio of marginal likelihoods](../epistemology/objects/answer/model-and-binding.md#^comparison-reports) is reported by the comparison | a binding of the same network to a model without inhibitory feedback |
| Grain | always | `quantitative`, when the pairs are compared by a metric · `qualitative`, when they are compared by a match of patterns or regimes | — |
| Version | always | a version identifier, and the time at which the binding was committed | version 2, committed before the recordings of version 3 |

- **The binding belongs to neither the model nor the answer.** One model grounds several answers, so a binding owned by an answer would be repeated across every answer that shares the model, together with its keys. The binding therefore stands between the model and the phenomenon, and an answer must cite the binding through which its claim bears on the target. ^binding-owner

- **The identifiability of each calibration parameter from the data must be stated in the binding.** When the structural discrepancy is ignored, a calibrated parameter can absorb the discrepancy and take a value without physical meaning [brynjarsdottir2014]. Whether each parameter is identifiable apart from the discrepancy must therefore be stated in the calibration provenance. ^calibration-provenance

- **A revised binding is a new version.** A change of a pair, a key, the domain or the discrepancy requires a new version with its own time of commitment. The earlier version must be kept unchanged, and the comparisons computed from it then stay unchanged too, so that a reader can tell a binding fixed before the data from a binding adjusted to them. A version of the data whose comparison motivated the revision counts as calibration data for the new version. The [calibration treatment](../epistemology/objects/answer/model-and-binding.md#^comparison-reports) is therefore reported in a comparison of the new version with those data, as for any data used to fit a parameter. ^binding-version

---
## Sources

Marks follow the [legend of reading marks](../../CONTRIBUTING.md#^reading-marks).

- [brynjarsdottir2014] ◐ Brynjarsdóttir & O'Hagan, "Learning about physical parameters: the importance of model discrepancy", *Inverse Problems* 30, 114007, 2014
- [giere2004] ◐ Giere, "How models are used to represent reality", *Philosophy of Science* 71(5), 742–752, 2004
- [kennedyohagan2001] ◐ [Kennedy & O'Hagan, "Bayesian calibration of computer models", *Journal of the Royal Statistical Society, Series B* 63(3), 425–464, 2001](https://doi.org/10.1111/1467-9868.00294)
- [weisberg2013] ◐ [Weisberg, *Simulation and Similarity: Using Models to Understand the World*, Oxford University Press, 2013](https://doi.org/10.1093/acprof:oso/9780199933662.001.0001)
