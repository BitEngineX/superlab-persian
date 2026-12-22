# Attribution & Copyright Notice (English version)

This is the English edition of [`NOTICE.md`](NOTICE.md). The Persian edition is the primary
document of this repository.

## 1) What this repository is

This repository is an **unofficial Persian translation and right-to-left interface** for
[`zelicerica/machine-learning-super-lab`](https://github.com/zelicerica/machine-learning-super-lab).
All original course content, lessons, Python labs, diagrams and media are the work of
**zelicerica**; the unmodified English source is preserved in `content/course.en.json` and
`docs/upstream-archive/README.upstream.en.md`.

* Upstream author: **zelicerica** — <https://github.com/zelicerica/machine-learning-super-lab>
* Original title: *Machine Learning Super Lab — Understand it. Run it. Prove it.*

## 2) License status of the upstream project

The upstream repository **publishes no LICENSE file**, so all upstream rights are reserved by
its author and no permission to redistribute or to create derivative works has been granted.
This translation is shared for educational use by Persian speakers only, with full attribution,
and is not an official release.

**Commitment:** if the author or any rights holder objects, the affected content will be removed
or the repository made private within **72 hours** of notice — no discussion required. Open an
issue in this repository or write to <bitengine305@gmail.com>.

The formal permission request is tracked publicly here:
<https://github.com/zelicerica/machine-learning-super-lab/issues/1>

## 3) What the MIT license covers

[`LICENSE`](LICENSE) applies **only** to the original work of this repository — the Persian
translation data (`translations/**`), the translation tooling (`tools/build_fa.py`,
`tools/fa_fragments.py`, `tools/fa_svg.py`, `tools/fa_png.py`, `tools/i18n_ui_*.py`), the RTL
style layer (`public/persian.css`) and the Persian documentation. It does not extend to upstream
code or text.

## 4) Third-party assets

| Asset | License | License file |
|---|---|---|
| **Vazirmatn** font | SIL Open Font License 1.1 | `public/fonts/OFL.txt` |
| **Mermaid** | MIT | `public/vendor/mermaid.min.js` |
| Background video and poster | part of the upstream project | `public/media/` |
| Python libraries (scikit-learn, PyTorch, …) | their own licenses | `lab/requirements*.txt` |

## 5) What was intentionally left unchanged

Lesson `id`, numbers, `kind`, `commands` (terminal commands), reference URLs, code blocks,
Mermaid diagram structure and correct quiz answers are identical to the upstream project, so that
every measured result and every teaching claim stays valid. `tools/build_fa.py` validates this
before writing the generated site.
