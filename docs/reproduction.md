
# TwinSeal - Reproduction Instructions

## 1. Overview

This document explains how to install, execute, and reproduce the preliminary TwinSeal synthetic health-data lifecycle demonstration.

The demonstrator provides an initial executable illustration of the research scenarios investigated by TwinSeal, including:

- Synthetic health-data generation.
- Derivation of health-related information.
- Processing and disclosure provenance.
- Successive information disclosures.
- Recipient-specific information accumulation.
- Illustrative inference from previously known and newly disclosed data.

The demonstration uses entirely synthetic data and does not require access to real patient records, external datasets, or third-party services.

**Important:** This is a preliminary research demonstrator. It does not represent a completed implementation of TwinSeal's proposed privacy capsules, adaptive authorization agent, privacy-exposure estimator, or verifiable evidence mechanisms.

## 2. Requirements

The following software is required:

- Python 3.10 or later.
- Git, for cloning the repository.

No third-party Python packages are required. All demonstration functionality uses the Python standard library.

The demonstration can run on Windows, Linux, and macOS.

## 3. Obtain the repository

Clone the public TwinSeal repository:

```bash
git clone https://github.com/KhMershad/TwinSeal.git
```

Navigate to the repository directory:

```bash
cd TwinSeal
```

Alternatively, download the repository as a ZIP archive from GitHub and extract it locally.

## 4. Execute the preliminary demonstrator

From the repository root, execute:

```bash
python examples/synthetic_lifecycle_demo.py
```

On systems where Python 3 is invoked using `python3`, use:

```bash
python3 examples/synthetic_lifecycle_demo.py
```

No configuration, environment variables, API keys, or additional data files are required.

## 5. Demonstration workflow

The script executes a deterministic synthetic health-data lifecycle consisting of seven stages.

| Stage | Description |
|---|---|
| 1 | Generates a fictional patient's health profile. |
| 2 | Derives an illustrative health indicator from the synthetic data. |
| 3 | Defines two recipients with different prior knowledge. |
| 4 | Discloses a blood-pressure measurement to the first recipient. |
| 5 | Discloses an additional health attribute to the same recipient, illustrating cumulative information exposure. |
| 6 | Discloses a derived health result to a different recipient. |
| 7 | Displays the processing and disclosure history. |

The two recipients have different prior knowledge and receive different information. This illustrates why the privacy implications of a disclosure can depend on what a recipient already knows and what has previously been disclosed to that recipient.

## 6. Expected output

Successful execution displays:

1. The synthetic patient profile.
2. The derived health indicator and its flagged attributes.
3. The recipients' prior knowledge.
4. Each simulated disclosure and its associated event record.
5. The information accumulated by each recipient.
6. Illustrative inferences generated from the available information.
7. A summary of the demonstration.

The output concludes with:

```text
END OF TWINSEAL SYNTHETIC DEMONSTRATION
```

The synthetic inputs and demonstration timestamp are fixed, making the scenario deterministic and reproducible across executions.

## 7. Reproducibility and data considerations

The demonstrator generates all input data internally using predefined synthetic values. Consequently:

- No real patient information is collected or processed.
- No external dataset needs to be downloaded.
- No network connection is required to execute the demonstration.
- Repeated executions use the same synthetic scenario.
- The demonstration does not modify external files or services.

## 8. Scope and limitations

The demonstrator is intended to illustrate the motivation and research scenarios underlying TwinSeal.

Its recipient-specific inference rules are simplified examples designed to show how information can accumulate across disclosures. They are not a formal privacy-exposure estimator and do not quantify actual information leakage.

The current demonstration does not implement:

- Cryptographically enforced privacy capsules.
- Inherited authorization policies for derived data.
- Patient-guided adaptive AI authorization.
- Formal cumulative or recipient-aware privacy accounting.
- Cryptographically verifiable execution evidence.
- Assurance that all data operations and disclosures are recorded.

These mechanisms constitute the principal research and development objectives of the proposed TwinSeal project.

## 9. Source code

The demonstrator is available at:

`examples/synthetic_lifecycle_demo.py`

The overall research architecture, objectives, threat model, and planned implementation are described in the repository's main README (../README.md).

## 10. License

TwinSeal is released under the GNU General Public License v3.0 (GPL-3.0). Refer to the repository's `LICENSE` file for the applicable terms.
