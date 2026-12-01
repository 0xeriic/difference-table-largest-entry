# The largest entry of a random difference table

**Eric Andrei Pupaza Mateica** · [ORCID 0009-0002-7693-8196](https://orcid.org/0009-0002-7693-8196) · Escuela de Ingeniería y Arquitectura (EINA), Universidad de Zaragoza

Preprint: [doi:10.5281/zenodo.24733903](https://doi.org/10.5281/zenodo.24733903)

## Results

These results concern the forward difference table of a uniformly random permutation.

**Location of the maxima.**
- With probability tending to one, the largest absolute difference occurs at the apex, the unique cell of highest order.
- The second largest occurs one row earlier.
- The paper identifies the joint fluctuations of these two magnitudes.

**Gaussian profile.** At depth of order √n below the apex, the sign-adjusted rows have a common Gaussian profile with covariance exp(−(s−t)²). The nearest zero of this profile gives the limiting depth of the first row that loses strict sign alternation.

**Gaussian input.** For independent Gaussian input:
- The probability that the apex loses is asymptotic to √2/(π√n).
- The penultimate row accounts for this probability up to a positive remainder of exact order n^{−3/2}.

**Exact counts.** The paper gives exact counts for small permutations, for comparison with the asymptotics.

**Open problem.** Whether the rate √2/(π√n) also holds for permutations.

## Repository contents

- `paper/`: the paper (`largest_entry.pdf`) and its LaTeX source.
- `code/`
  - `verificar.py`: exact permutation counts, checks of the apex and slope identities, and a cross-check of two constructions of the table. It writes its output to `resultados.txt`.
  - `check_independent.py`: an independent check. It covers the exact covariances, the conditional variance, and a Gaussian simulation.
- `data/`
  - `resultados.txt`: output of `verificar.py`.
  - `check_independent_output.txt`: output of `check_independent.py`.

The scripts need only the Python standard library.

## Use of AI

This research was carried out with substantial assistance from AI systems (OpenAI's GPT through Codex, and Anthropic's Claude). AI agents drafted proofs, wrote and ran the code, and checked the results. The author directed the work, reviewed it and takes full responsibility for its content.

## License

- Paper (`paper/`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Code and data: MIT (see `LICENSE`).

## Citation

> E. A. Pupaza Mateica, *The largest entry of a random difference table*, Zenodo preprint, 2026, doi:10.5281/zenodo.24733903.
