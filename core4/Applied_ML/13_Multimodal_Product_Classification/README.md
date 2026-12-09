# Multimodal Product Classification: Technical Case Study

Natural language processing · Computer vision · Model evaluation · Ensemble learning

A portfolio case study of a team project from my Data Scientist training (Liora, 2026). Marketplace products are sorted into catalogue categories using both their text and their photo. This folder documents the project and my own part in it. It contains no data and no runnable code.

## Project objective

Assign each product listing to the right catalogue category, using its title, an optional description and a product photo.

The two inputs complement each other:

- The **same photo** can appear with different labels, so the image alone is not enough.
- The **title** can separate products that look alike in a photo.

The project tested whether combining language and appearance improves the category decision.

## My role

![My role in the project](diagrams/role_overview.svg)

*Illustrative diagram drawn for this portfolio; not an original project diagram.*

## My contributions

| Workstream | My role |
|---|---|
| Data preparation | Prepared the product text for my own model, keeping the original-language wording instead of relying only on translations. |
| Text classification | Developed an additional text classifier on the original-language text, to keep brand names and product terms that translation can lose. |
| Multimodal integration | Extended the team's initial fusion stage, designed by a teammate, from four to five models by adding my classifier. |
| Evaluation | Compared the four-model and five-model blends under the same settings: my model added **0.320 macro-F1 points**. |

## Results (team result)

The final submission candidate combines **five models**: three text classifiers and two image classifiers.

| Metric | Score |
|---|---|
| Macro F1 | **90.113%** |
| Accuracy | 90.978% |
| Weighted F1 | 90.954% |

- Measured with **internal cross-fitting** (out-of-fold predictions), not on the hidden test labels.
- Predictions were also produced for the hidden test set; its labels are not available, so no official test score is claimed.

## Technical approach

| Branch | Models |
|---|---|
| Text: title + description | DistilBERT and a LinearSVC baseline (teammates), plus my original-language text classifier |
| Image: product photo | CLIP features + XGBoost, EfficientNet (teammates) |
| Fusion | The five sets of class scores are combined into one category decision |

- **Validation:** every model produces out-of-fold scores, so the fusion only learns from predictions on products the models did not train on.
- **Fusion:** scores are combined at the prediction level, so each model can be trained, tuned and replaced on its own.
- **Evaluation:** macro F1 is the main metric, so rare categories count as much as common ones; accuracy and weighted F1 alongside.

![Fusion pipeline](diagrams/fusion_pipeline.svg)

## Engineering decisions

- Keep a model on the **original-language text**, because translation can lose brand names and product terms.
- Measure a new model's value by comparing blends **fitted under the same settings**.
- Train the fusion on **out-of-fold scores**, to avoid trusting overconfident models.
- Use **macro F1**, because the categories have very different sizes.

## Team collaboration and attribution

This was a team project. Teammates developed the DistilBERT and LinearSVC text models, the two image models (CLIP + XGBoost and EfficientNet) and the initial fusion stage. I added the original-language text classifier and extended the fusion to the five-model blend. The final classifier is a shared team result, not my individual achievement.

## Technologies used in my work

| Area | Tools and methods |
|---|---|
| Data preparation | Python, pandas |
| Text classification | scikit-learn |
| Ensemble and evaluation | Out-of-fold predictions, macro F1, blend comparison |
| Collaboration | Git, GitHub |

## Further reading

- [Methodology](docs/methodology.md): problem, models, cross-fitting and evaluation
- [Technical decisions](docs/technical_decisions.md): trade-offs behind the design
- [Lessons learned](docs/lessons_learned.md): what I would keep and change
- [Validation strategy](diagrams/validation_strategy.svg): how out-of-fold scores are produced

## Confidentiality and scope

This case study was written independently for portfolio purposes. It includes no project code, data, data samples, product images, prediction files or trained models, and no other team members' materials. The figures above are internal team results from cross-fitting; they are not independently verified, and the test labels are hidden. Diagrams explain general concepts and do not reproduce the original implementation.
