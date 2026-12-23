# France Tax Calculator

Small desktop window (Tkinter, in French) that estimates the tax of an **apprentice** in France on a profit-sharing bonus and on crypto gains.

It does not compute the income tax of a household: use [impots.gouv.fr](https://www.impots.gouv.fr/) for that.

## Prerequisites

- Python 3.7+ with Tkinter (`sudo apt install python3-tk` on Debian/Ubuntu, `sudo pacman -S tk` on Arch)

## Usage

```bash
python3 impot.py
```

Fill in the fields, then click **Calculer**:

| Field | Meaning |
|-------|---------|
| Salaire annuel brut | Apprentice salary of the year |
| Montant de la prime | Profit-sharing bonus (intéressement) |
| Prime placée | Checked: invested in a PEE/PER, so no income tax. Unchecked: paid out, so taxable |
| Gains / Pertes crypto | Gains and losses of the year |
| Barème progressif | Checked: progressive scale. Unchecked: flat tax (PFU) |

Amounts can be written `1500.50` or `1 500,50`. An empty field counts as 0.

## Rates Used

Income of 2025, declared in 2026. They are constants at the top of `impot.py`, to update every year:

| Constant | Value |
|----------|-------|
| `SEUIL_EXON_APPRENTI` | 21,622 EUR: apprentice salary exempt from income tax |
| `TAUX_CSG_CRDS_PRIME` | 9.7 %: social levies on the bonus, invested or not |
| `TAUX_SOCIAUX_CRYPTO` | 18.6 %: social levies on crypto gains |
| `TAUX_IR_PFU` | 12.8 %: income tax part of the flat tax (31.4 % in total) |
| `TAUX_IR_BAREME` | 11.2 %: **example** of income tax rate for the progressive scale |

## Limits

- Simplified estimate, for information only
- Under the exemption threshold, crypto gains are counted with 0 % income tax
- Does not apply the 305 EUR yearly exemption on crypto sales
- Always check with the official tax authorities

## License

MIT License - See LICENSE file for details.
