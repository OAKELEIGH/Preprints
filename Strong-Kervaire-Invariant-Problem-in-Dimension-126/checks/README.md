# Finite calculations for *The Strong Kervaire Invariant Problem in Dimension 126*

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
```

The first two commands are alternatives. The second also reads the proof archives. The programs do not download any files. The large third-party datasets and the generated TSV files are omitted from the repository.

## Reading the output

**Basis and spectral sequence tables.** The comparison checks all 128,679 basis records in eight shared tables, including the cone of the 30-stem class as an extra check. It tests equality of the id, bidegree, monomial and representative. The spectral sequence tables can differ. There are 1,174 spectrum and bidegree pairs per release in the export, including neighboring degrees. Blank groups have an explicit row of type `empty`. Neither the number of exported rows nor the number of locators counts the results required by the proofs.

The column `ss_id` belongs to the spectral sequence table. The column `basis_ids` uses the database basis, while `local_base` is zero-based within the bidegree. The chart numbering in the paper is a separate convention. For `out` the differential is in target coordinates. For `in` the displayed differential field gives the source. For `open` and `in-bound` a question mark indicates an unspecified value. A `cycle` row gives no outgoing differential and may still be hit. See [Notation 3.5 and Section 4](https://arxiv.org/pdf/2412.10876v2#page=13).

**Proof records.** With both proof archives the script verifies 21 specified depth-zero records by id, bidegree, source and target, including zero values. For an assigned outgoing row it also looks for a depth-zero record in the same release. The locator gives part, id and reason. Targets are compared modulo earlier boundaries. The prefix `mod/` allows changing the source by a recorded cycle on that page. A locator of `CW49 basis.d2` records agreement with the CW49 secondary differential column. An empty locator means that the script uses only the table for that row. These are checks against the original computational results. The programs do not replay the full deduction trees or reconstruct the underlying resolutions.

**The two parts.** In Section 7, `auxiliary.py` reads all differential data from CW49, where the sphere differential under study is open. Only second-page information is read from CW210. In Part II, `products.py` checks cell maps, short boundary ranks, and 48 products by polynomial reduction. It checks an additional cone calculation that the final proof in Section 17 avoids. The passage from rank four to rank five uses the geometric boundary proved in Proposition 14.1. The two fifth differentials are deductions in the paper. The checks do not assume either value.
