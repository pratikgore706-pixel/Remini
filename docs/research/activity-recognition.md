# Activity recognition methodology

## Scope

The wearable contains an MPU6050 accelerometer and gyroscope module. The initial code computes window-level acceleration magnitude mean and variance and gyroscope magnitude mean. A transparent motion threshold is provided for software exercise only. No classifier is trained, and no fall detector is clinically validated.

## Acquisition and features

Keep sensor units explicit (acceleration in `g`, angular rate in degrees/s after conversion), timestamp at acquisition, record dropped samples, and preserve sensor orientation metadata. Start with fixed-size windows and report the effective sample rate. Useful exploratory features include vector magnitude, gravity-removed acceleration, variance, RMS, axis correlations, gyro magnitude, and temporal transitions. Filtering/window size must be selected from measured sampling behavior, not assumed.

## Labeling and evaluation

Define labels operationally before collecting data. Separate training and evaluation participants and environments. Report per-class precision, recall, confusion matrices, latency, missing-data behavior and confidence intervals. Test natural daily activity and clothing/placement variation. Public datasets such as [SisFall](https://doi.org/10.3390/s17010198) have population and protocol limitations; its paper reports reduced performance on older participants. Cross-dataset evaluation is important ([Silva et al. 2024](https://doi.org/10.1016/j.measurement.2024.114992)).

## Fall-related boundary

An impact-like pattern or posture transition can be a research feature only. A wearable classifier can produce false positives and false negatives, and laboratory performance does not establish clinical effectiveness. This repository must not use a “fall detected” claim or emergency workflow. Future work requires risk analysis, real-world validation, human factors review, and appropriate clinical/research governance.

## Quality behavior

If samples are stale, nonfinite, clipped, or insufficient, activity state is `unknown`. Sensor failure must not be interpreted as immobility. Motion artifact should reduce confidence in optical estimates rather than being converted into a vital sign.
