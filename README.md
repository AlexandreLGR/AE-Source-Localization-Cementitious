🇫🇷 [Lire en français](README.fr.md)

[![demo](https://github.com/AlexandreLGR/AE-Source-Localization-Cementitious/actions/workflows/demo.yml/badge.svg)](https://github.com/AlexandreLGR/AE-Source-Localization-Cementitious/actions/workflows/demo.yml)

# Locating acoustic emission sources in a cementitious composite (TDOA)

**3D localization of acoustic emission sources in a cementitious specimen under bending: one real test taken to failure, recorded by 6 sensors.** The mean position of the group of sources is estimated at x = 10.1 cm (between 9.3 and 10.9 cm, an interval which also contains midspan), and the signals that repeat are centred at 10.5 cm, for a crack observed between 10.3 and 10.8 cm. Source by source, localization remains to be demonstrated: random arrival times still give similar positions. The way forward is identified: better dated signals and a calibration on known sources. A public 2D demo runs the same pipeline on simulated data.

![2D demo: true sources, estimated positions and 95 % uncertainty ellipses](demo/demo_2d.png)

*The 2D demo, on simulated data: each source comes with its 95 % uncertainty ellipse and its quality class. These are not the research results.*

## At a glance
| | |
|---|---|
| Problem | Find where waves start inside a cementitious specimen, from the differences in their arrival times |
| Method | Hit grouping, channel delay correction, 3D multilateration, uncertainty and quality class for each source |
| Main result | Group of sources centred at x = 10.1 cm (9.3 to 10.9 cm), for a crack between 10.3 and 10.8 cm; source-by-source localization remains to be demonstrated |
| What the demo shows | Delays and velocity recovered from the events alone, median error cut by half, uncertainties checked (96 % of the sources inside their 95 % ellipse), effect of sensor placement quantified |
| Skills involved | Acoustic emission, signal analysis, wave propagation in heterogeneous media, inverse problems, uncertainty quantification |

## What is public and what is not
The code and demo are in 2D on purpose: the research work is in 3D and its code is not released.

| | Research work | Public demo |
|---|---|---|
| Geometry | 3D, prismatic specimen, 6 sensors | 2D plate, 6 sensors |
| Data | A real test, taken to failure | Simulated |
| Localization | 3D least squares, channel delays corrected, velocity estimated from the data | 2D least squares, delays and velocity estimated from the simulated events |
| Uncertainty | Monte Carlo on arrival times and velocity, quality classes | Monte Carlo on arrival times, velocity and delays, quality classes |
| AE analysis | Hit parameters, RA–average frequency plane, wavelet transform | Same plots on simulated bursts (spectrogram instead of wavelets) |

![Synthetic 3D animation: simulated crack, 6 sensors](demo/demo_3d_simulated.gif)

*A 3D animation as an illustration: the sources are drawn at random and the sensor layout is generic. No research data.*

> This is a Master's research project (M1 Acoustics and Vibration, Le Mans Université). The test was run in 2025 and the results were reworked in 2026 with new code.

## Problem
When a cementitious material gets damaged, it releases small elastic waves. The question is whether their starting point can be recovered from arrival-time differences, with an algorithm that is fully understood from end to end, and above all how far each position can be trusted.

## Physical background
This material is anything but uniform: aggregates, cement paste, interfacial zones and pores disperse, attenuate and scatter the waves. Acoustic emission is passive, so the sensors only listen to what the specimen emits under load. Wavelengths are of the same order as the 40 mm section, which means that assuming a straight path at a single velocity remains an approximation.

## Mathematical model
For a source at position p, emitting at time t_e, and a sensor i placed at s_i:

$$\lVert \mathbf{s}_i - \mathbf{p} \rVert = v\,(t_i - t_e)$$

There are four unknowns (x, y, z, t_e). With five or six sensors, there is some slack left to check the solution. With four, the residual is zero by construction and says nothing about quality: such events are always classed doubtful.

## Data
- Specimen B22: a 20 × 4 × 4 cm prism of cementitious composite (not pure concrete).
- Three-point bending to failure, with a maximum load of 1800 N.
- Six Micro80 sensors (Mistras), three on the front face and three on the back face.
- Waveforms sampled at 1 MHz. The raw data are not in this repository.

## Signal processing
1. Hits are grouped into events seen by 4, 5 or 6 sensors.
2. Each channel triggers with its own delay. It is estimated from the data, then corrected.
3. The wave velocity is also estimated from the data: about 3200 m/s, though it moves with the settings (2400 to 3900 m/s).
4. Each source is located by least squares, from several starting points, inside the specimen.
5. Each source gets a quality class based on several consistency indicators.

## Results
| Events | Count |
|---|---|
| Hit groups | 1676 (598 with 4 sensors, 811 with 5, 267 with 6) |
| Located sources | 1175 |
| Class A, reliable | 108 |
| Class B, correct | 80 |
| Class C, doubtful | 987 |

What follows only relies on the 188 class A and B sources, 16 % of the total. The others are too uncertain to be read one by one.

| Position along the beam (x) | Classes A and B | Class C |
|---|---|---|
| Median | 11.6 cm | 12.0 cm |
| Middle half of the sources | 10.8 to 12.4 cm | 10.8 to 13.4 cm |
| Sources within 1 cm of the middle of the crack | 78 out of 188 (41 %) | 32 % |

## How far can each position be trusted?
Two control runs separate what is established from what remains to be shown.

**Random arrival times.** Times are drawn sensor by sensor among the delays measured on that sensor, then go through the same computation.

| Class A and B sources | Test | Random times (5 draws) |
|---|---|---|
| Number | 188 | 67 to 77 |
| Median x | 11.6 cm | 11.3 to 11.9 cm |
| Within 1 cm of the middle of the crack | 41 % | 33 to 60 % |

The test keeps far more sources than chance, so the events are consistent in time. Their positions, however, look like those obtained from random numbers: they mostly reflect where the sensors are.

**One sensor hidden.** The source is located with the other five sensors, then the hidden arrival time is predicted (133 events seen by 6 sensors, not used for calibration).

| Method | Median prediction error |
|---|---|
| 3D localization | 4.4 µs |
| No localization (one fixed offset per sensor) | 4.0 µs |

With the current dating, computing a position does not yet predict the data better than assuming that all sources sit at the same place.

**The method itself is not the problem.** In a simulation, sources spread over ±5 mm along the beam and dated with 4 µs of noise behave the same way, while 0.5 µs of noise lets the localization stand out clearly. The bottleneck is therefore identified: the dating of weak signals. Indeed, 61 % of the hits exceed the threshold by less than 6 dB. On the same hit, the gap between threshold crossing and waveform picking (AIC) goes from +12 µs for weak signals to -3 µs for strong ones, which is several centimetres of travel.

As the test goes on, the computed positions move towards the crack:

| Class A and B sources | Median x | Within 1 cm of the middle of the crack |
|---|---|---|
| First third | 12.1 cm | 27 % |
| Second third | 11.7 cm | 37 % |
| Last third | 11.2 cm | 61 % |

A random ordering does not produce such a shift (less than 1 chance in 1000). Its cause is not established: signals also get weaker during the test, and the date of an arrival depends on its strength. It is an encouraging sign, which a calibration will confirm or not.

## Mean position of the group of sources
A second processing does not look for each source, but for **the point that explains the mean arrival pattern** of the 267 events seen by 6 sensors. The signal is filtered between 100 and 400 kHz before picking, which halves the dating error. No channel delay is fitted, so nothing can make up for a position error.

| Control | Result |
|---|---|
| Hidden sensor, 66 reserved events, with the sensor layout in use | 3.8 µs error |
| Same test without localization, nothing fitted either | 6.4 µs error |
| Rank of this layout among the 720 assignments of positions to channels (median 9.1 µs) | 9 |
| Mean position of the group | **x = 10.1 cm** (9.3 to 10.9 cm at 95 %, assuming a 2 µs error per channel) |
| Repeating signals (8 families, 41 events) | 10.5 cm, against 10.25 cm by chance at equal strength (p = 0.017) |

The crack plays no part in this computation. It falls inside the interval of the group, and the repeating signals, which may come from one microcrack active again and again, are centred on it.

Three reservations:
- the result holds for the group, not for each source: with offsets fitted on the data, localizing does no better than not localizing;
- the interval cannot separate the crack from midspan (x = 10 cm);
- it assumes the declared wiring: other assignments explain the mean pattern better and would place the group between 7.6 and 12.4 cm.

## Precision
For lack of a source at a known position, the actual error was not measured. What follows is a computed uncertainty.

For each of the 188 sources, the position is computed again 150 times while two inputs vary: the arrival times, with a standard deviation equal to the residual of the source (2 µs at least), and the velocity, drawn between 3200 and 3900 m/s, the two values obtained with these settings. The resulting spread gives the uncertainty. It measures how stable each computation is, not how close it is to the truth, and it is optimistic: the noise assumed is often far below the dating errors described above.

| Direction | Median standard deviation |
|---|---|
| x, length | 0.8 cm |
| y, height | 1.0 cm |
| z, thickness | 0.7 cm |

- **Height is not determined.** Positions drawn at random over the 4 cm height would give almost the same standard deviation (1.15 cm).
- **Velocity matters little along x.** Going from 3200 to 3900 m/s moves the median by 0.4 cm.
- **Geometry and delays matter much more.** An earlier computation, with a former sensor layout that has since been dropped, a longer grouping window and other delays, kept 47 class A and B sources (with less strict class rules) with a median at 10.2 cm. That is a 1.4 cm difference, and the table above does not account for it.

## Validation
The group position has passed a first internal check; absolute validation is **the next step**. For sources taken one by one, the median sits about 1 cm from the observed crack. The present data cannot yet tell how much of this comes from the crack, since random arrival times give medians from 11.3 to 11.9 cm. The distance to the crack is also an imperfect yardstick, since sources can be emitted outside it (friction at the supports, crushing under the load, surrounding microcracking).

The earlier computation landed closer to the crack, but its sensor layout is no longer the one in use. Preferring it for that reason would amount to assuming the result. Only a source at a known position would make it possible to measure the actual error. Nor would the crack be an independent check: the class thresholds were tuned on this very specimen.

## Limitations
- A single specimen, so no statistics.
- Source by source, the present precision is not yet enough to tell the positions apart from chance (see above). The quality classes measure internal consistency, not accuracy.
- Many signals are weak, and their dating is the main limit identified.
- 84 % of the sources are classed doubtful, and 72 % are stuck against a face of the specimen (none of class A or B).
- Height is not determined, because of where the sensors are.
- The sensor positions in use were not all measured again on the specimen. The data support this layout without proving it: a minority of other assignments of positions to channels fit the times as well or better.
- The force curve is not synchronised with the acoustic emission.

## What this project does not do
There is no beamforming and no machine learning, and the method is nothing new. The aim is to apply known methods and observe where they reach their limits on real data.

## Industrial relevance
Acoustic emission localization is used to monitor concrete structures. This study of one laboratory specimen does **not** demonstrate that capability.

## Code
[`src/`](src/README.md) holds the **2D demo version** ([how to run it](demo/README.md)). It follows the steps of the research work, rewritten for 2D:

1. **The emission time is an unknown of the fit.** All sensors therefore carry the same weight, instead of depending on the noise of a reference sensor.
2. **Channel delays and velocity are estimated from the events**, with a cost function that resists hits dated too late.
3. **Each source gets an uncertainty ellipse**, by Monte Carlo on arrival times, velocity and delays.
4. **The quality class** combines the residual, the size of the ellipse and the number of sensors.

A [step-by-step notebook](demo/walkthrough.ipynb) follows one event, from its arrival times to its quality class.

Over 600 simulated events with 2 µs of noise, the median error is 6 mm, against 13 mm when the delays are ignored:

![2D demo: position error versus noise, with and without estimating the delays](demo/demo_2d_noise.png)

Three simulated studies complete the demo:

- **Where should the sensors go?** With 2 µs of noise, the expected error is 5 mm when the sensors surround the plate, and 22 mm when the same sensors are lined up on one edge. The map can be computed before the test.
- **What if their positions are wrong?** With a 2 cm error on each coordinate, the median error goes from 6 to 14 mm. Above all, only 73 % of the sources stay inside their 95 % ellipse: the computed uncertainty becomes too optimistic. The computed uncertainty of the real test is optimistic too, mainly because of the dating of weak signals.
- **How should a wave be dated?** On simulated bursts, the AIC criterion is off by 2 µs at the median, against 6 µs for a fixed threshold.

![2D demo: expected error depending on sensor placement](demo/demo_2d_error_map.png)

These figures describe the demo, not the precision of the research work.

## Future work
- Calibrate with pencil-lead (Hsu-Nielsen) breaks, to finally measure the actual error.
- Measure the sensor positions and the wave velocity on the specimen.
- Get stronger signals (coupling, gain, threshold) and use the same pre-trigger on all channels.
- Extend picking on the filtered signal to the localization of each source.
- Confirm on the set-up which position each channel is wired to.
- Synchronise force and acoustic emission, then test several specimens.

## References
Grosse & Ohtsu (2008), *Acoustic Emission Testing*, Springer.

## Author
Alexandre Laguerre · [LinkedIn](https://www.linkedin.com/in/alexandrelaguerre/)

© 2026 Alexandre Laguerre. All rights reserved: no reuse without written permission.
