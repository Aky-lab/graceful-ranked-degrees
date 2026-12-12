# A ranked-degree obstruction to graceful leaf insertion

[Read the paper](paper.pdf) · [LaTeX source](paper.tex) · [Verifier](verify.py) · [Changelog](CHANGELOG.md)

The tail sums of ranked degree excesses form the degrees of an auxiliary simple graph. In an infinite family every order-preserving insertion slot violates a graphicality inequality, even allowing arbitrary rewiring at fixed ranked degrees. Two explicit swaps give a graceful labeling of each target.

## Reproduce

Run `python verify.py` with standard Python 3. Build with `pdflatex -halt-on-error paper.tex` twice. The verifier enumerates all edge-start rows through eight edges and tests every insertion gap for padding sizes 0 through 64.

## Status and provenance

Preprint from the Aky-lab graceful-tree project, directed by Akram Younso. The GTC research agent developed the argument. Codex prepared the manuscript and checked the proof and computations. The general statements have written proofs; the script provides finite checks. Independent specialist review and priority assessment are open.

The closest incidence-matrix comparison located was [Dagal and Hugo](https://doi.org/10.21203/rs.3.rs-3837190/v1). Their paper classifies incidence matrices by degree sequence. The features requiring priority review here are the auxiliary tail-sum degrees and their all-slot application..

## Release v1.0

Extended the obstruction to an infinite family of ranked profiles with exactly two full-spectrum realizations, both cyclic.

The manuscript and its TeX source are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

We welcome research support for access to models and computing resources. Contact [Akram Younso](mailto:AkramYounso@protonmail.com).
