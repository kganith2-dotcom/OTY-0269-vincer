# Next implementation interfaces

- Data adapter: load official organiser files and emit aligned raster layers plus metadata.
- Prediction: fit/evaluate ignition-risk model only if suitable labelled examples exist.
- Fire behaviour: implement and unit-test Rothermel equations only when input parameters are available.
- Agents: define unit state, capacity, availability, dispatch and safety constraints.
- Optimisation: solve constrained allocation and compare with nearest-available baseline.
- Trust: record input provenance, missingness, uncertainty and explanation for every recommendation.
