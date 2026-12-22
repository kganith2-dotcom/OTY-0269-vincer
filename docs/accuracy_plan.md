# Accuracy and validation plan

## Before official data arrives
- Validate grid dimensions, finite values, physical ranges and units.
- Keep synthetic data isolated to demo/test paths.
- Fix random seeds for reproducible tests.
- Report the prototype spread kernel as uncalibrated.

## Once organiser data arrives
1. Inventory files, coordinate reference systems, units, spatial/temporal coverage and labels.
2. Identify available fuel, moisture, weather, terrain, ignition and observed-perimeter data.
3. Resample continuous variables with suitable interpolation; categorical fuel classes with nearest-neighbour or domain-approved remapping.
4. Establish a spatial and/or temporal holdout before model tuning.
5. Train simple baselines first, then compare more complex models.
6. Calibrate risk probabilities and report Brier score/reliability when labels permit.
7. Validate spread against observed perimeters using intersection-over-union, perimeter distance and burned-area error where suitable observations exist.
8. Run paired baseline and optimised response scenarios with identical seeds, ignition points and environmental conditions.
9. Report mean, spread/uncertainty intervals and number of runs; never report only the best run.

## Rothermel implementation gate
A defensible Rothermel surface-fire calculation requires appropriate fuel model parameters and moisture inputs, plus wind and slope handling. If the supplied data lacks required fuel parameters, document the gap and use a clearly labelled calibrated/empirical alternative rather than inventing fuel properties.
