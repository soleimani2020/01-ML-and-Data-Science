# Multimodal Product Classification: Case Study

Natural language processing · Computer vision · Model evaluation · Ensemble learning

A portfolio case study of a team project from my Data Scientist training (Liora, 2026). Marketplace products are sorted into catalogue categories using both their text and their photo. This folder documents the project and my part in it. It contains no data and no runnable code.

![Architecture](diagrams/architecture.svg)

## Project objective

A marketplace seller supplies a title, an optional description and a product photo. The task is to assign the right catalogue category.

A good category suggestion helps catalogue staff route new listings and helps buyers find relevant products.

The two sources of information complement each other:

- The **same photo** can appear with different labels, so the image alone is not enough.
- The **title** can separate products that look alike in a photo.

The project tested whether combining language and appearance improves the category decision.

## Results (team result)

The final submission candidate combines **five models**: three text classifiers and two image classifiers.

| Metric | Score |
|---|---|
| Macro F1 | **90.113%** |
| Accuracy | 90.978% |
| Weighted F1 | 90.954% |

- Measured with **internal cross-fitting** (out-of-fold predictions), not on the hidden test labels.
- Adding the **original-language text classifier** gained **0.320 macro-F1 points** over a four-model blend fitted under the same settings.
- Predictions were also produced for the hidden test set. Its labels are not available, so no official test score is claimed here.

## Technical approach

| Branch | Models |
|---|---|
| Text: title + description | DistilBERT, two LinearSVC classifiers (one of them on the original-language text) |
| Image: product photo | CLIP features + XGBoost, EfficientNet |
| Fusion | The five sets of class scores are combined into one category decision |

![Fusion pipeline](diagrams/fusion_pipeline.svg)

Details: [methodology](docs/methodology.md) · [technical decisions](docs/technical_decisions.md) · [lessons learned](docs/lessons_learned.md)

## My contributions

> **To fill in:** list only the parts you built yourself. For example:
>
> - [ ] Model or component you built, and what you tried
> - [ ] Experiments you ran and what they showed
> - [ ] Analysis, evaluation or presentation work you did

## Team collaboration and attribution

This was a team project. Models, experiments and the final blend not listed under *My contributions* were built by my teammates, and the five-model submission is a shared team result.

## Technologies

Python · pandas · scikit-learn (LinearSVC, TF-IDF) · Hugging Face Transformers (DistilBERT) · CLIP · XGBoost · EfficientNet · Git

## Scope

- No data, data samples, credentials or confidential material are included.
- The figures above are internal team results from cross-fitting. They are not independently verified, and the test labels are hidden.
