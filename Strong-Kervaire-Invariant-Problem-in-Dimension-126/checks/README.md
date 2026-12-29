# Stems 62 and 126 · Finite checks

[Paper overview](../README.md) · [Open PDF](../Strong-Kervaire-Invariant-Problem-in-Dimension-126.pdf)

The [section guide](sources.md) identifies the external calculations and their roles in the proofs.

These checks use the standard library of Python 3.11 or later with SQLite deserialization enabled. Keep assertions enabled. Run the commands in this directory. All paths in capitals below stand for local files or folders. The programs read data without executing chart JavaScript.

## Inputs

- From the [49-spectrum release](https://doi.org/10.5281/zenodo.14875532) unpack the SQLite databases into `DB49`, the CSV tables into `CSV49` and the three proof CSV files into `PROOFS49`. Use the folders containing the files directly. In particular `DB49` contains `S0_AdamsSS_t261.db`.
- From the [210-spectrum release](https://doi.org/10.5281/zenodo.14475507) keep `kervaire_database.zip` and `proofs_csv.zip` compressed. They are named `DB210.zip` and `PROOFS210.zip` in the commands.
- For the product check, put the sphere, Moore and two three-cell charts from [the pinned Kervaire collection](https://github.com/WayneLin92/WayneLin92.github.io/tree/6aa18f44c615d767717024acdc526914db500913/ss/kervaire) in `CHARTS`. The expected names are `S0.js` (also accepted as `LWX.js`), `C2.js`, `C2h5.js` and `DC2h5.js`.

## Commands

```sh
python inputs.py DB49 DB210.zip --output rows.tsv
python inputs.py DB49 DB210.zip --proofs49 PROOFS49 --proofs210 PROOFS210.zip --output rows-with-proofs.tsv
python auxiliary.py CSV49 DB49 DB210.zip
python products.py CSV49 DB210.zip CHARTS
python hensel.py CSV49 CHARTS
python flags.py CSV49 DB210.zip CHARTS
```

The first two commands are alternatives. The second also reads the proof archives. The programs do not download any files. The large third-party datasets and the generated TSV files are omitted from the repository.

## Reading the output

**Basis and spectral sequence tables.** The comparison checks all 128,679 basis records in eight shared tables, including the cone of the 30-stem class as an extra check. It tests equality of the id, bidegree, monomial and representative. The spectral sequence tables can differ. There are 1,238 spectrum and bidegree pairs per release in the export, including neighboring degrees. Blank groups have an explicit row of type `empty`. Neither the number of exported rows nor the number of locators counts the results required by the proofs.

The column `ss_id` belongs to the spectral sequence table. The column `basis_ids` uses the database basis, while `local_base` is zero-based within the bidegree. The chart numbering in the paper is a separate convention. For `out` the differential is in target coordinates. For `in` the displayed differential field gives the source. For `open` and `in-bound` a question mark indicates an unspecified value. A `cycle` row gives no outgoing differential and may still be hit. See [Notation 3.5 and Section 4](https://arxiv.org/pdf/2412.10876v2#page=13).

**Proof records.** With both proof archives the script verifies 23 specified depth-zero records by id, bidegree, source and target, including zero values. These comprise 16 rows from CW49 and 7 from CW210. For the [two current pairs of generalized Leibniz records](sources.md#leibniz-rules-and-proof-records) it also checks the reason, map and crossing flag of the input Adams differential. The programs do not replay the full deduction trees or reconstruct the underlying resolutions.

For an assigned outgoing row the export also looks for a depth-zero record in the same release. The locator gives part, id and reason. Targets are compared modulo earlier boundaries. The prefix `mod/` allows changing the source by a recorded cycle on that page. A locator of `CW49 basis.d2` records agreement with the CW49 secondary differential column. An empty locator means that the script uses only the table for that row. The export includes later differentials and neighboring degrees beyond those needed in the paper.

## Which checks support which steps?

| Program | What it checks | What the text supplies |
| --- | --- | --- |
| `inputs.py` | Matching basis tables, selected proof records, named rows and subspaces | Which entries apply to the chosen cellular models |
| `hensel.py` | The two rank sums in §5 for both allowed targets, the projection window in §6 and the low sphere calculations in §§5 and 7 | The realization kernel bound and loss of four layers |
| `auxiliary.py` | The joint correction bounds in §8 and the comparisons in Appendix B using CW49 differentials and CW210 second-page maps | Naturality, the product rule and the comparison on the pushouts |
| `products.py` | Cell maps, 51 product reductions including the tests in §§6 and 9, the contraction in §14 and the $j_K$ image in §18, and an independent rank check for §§15–16 | The shared lift in Appendix A, the Moore pairing in §12, the lift over $\nu^2$ in §14, the $d_3$ argument in §18, the geometric fifth differentials and the shared Toda choices |
| `flags.py` | The Nishida calculation in §4, the three boundary denominators and the unique projected $d_2$-cycle in §13, finite and complete quotients, the vanishing of $B_2$ at $D(61,9)$ in §15, the five projection coordinates and the sphere functional in §16, and boundary and differential entries for §§19–20 | Realization of the Moore map, the comparison of prescribed lifts, the exceptional lift in Lemma 16.2, the choice of the square representative and the Tate marking |

In §7 the short proof uses CW210 record 20/19041529. The optional argument in Appendix B avoids that differential table. In §16 the paper tests the required class by surjectivity on a length-four quotient. The separate rank check in `products.py` adds the boundary proved in Proposition 15.1 to the four assigned directions.

The optional command `python pairing.py CSV49 DB210.zip CHARTS` checks the [direct pairing inputs](sources.md#changing-the-pairing-input) in the available range. It is independent of the proof of §14.

For comparison with revision 4, add `--compare-rev4` to the commands for `inputs.py` with proof files, `products.py` and `flags.py`. This restores seven archived records (four from CW49 and three from CW210), the earlier calculation for §14, the stem-77 calculation and the full sphere windows. Section 18 now uses the image of $m_{1613}$ in the cofiber of $T$, and §19 uses the dual differential and the sphere boundary denominator.

Run the commands above on the unmodified archives. The checksum checks refer to the published files. No script assumes the values of the fifth differentials derived in §§14 and 16. The programs check specific finite inputs and their consequences in linear algebra. They do not establish homotopy coherence, reconstruct the resolutions or certify the paper as a formal proof.
