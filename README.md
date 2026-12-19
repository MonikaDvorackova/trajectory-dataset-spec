# Trajectory Dataset Spec

[![CI](https://github.com/MonikaDvorackova/trajectory-dataset-spec/actions/workflows/ci.yml/badge.svg)](https://github.com/MonikaDvorackova/trajectory-dataset-spec/actions/workflows/ci.yml) · [MIT license](LICENSE)

## Overview

Defines a JSONL episode schema for world-model training and evaluation: observation, action, reward, termination flags, step order, and provenance. The included three-step fixture is synthetic and only demonstrates the schema.

## Quickstart

```sh
python3 main.py
```

## Verification

```sh
python3 -m unittest discover -v
```

## Scope and limitations

Synthetic fixture; no full dimensional or dataset split validation.

## Portfolio

Part of the [engineering prototype collection](https://github.com/MonikaDvorackova/MonikaDvorackova/blob/main/ENGINEERING.md).
