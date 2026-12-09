# Multimodal Product Classification: Technical Case Study

Natural language processing · Computer vision · Model evaluation · Ensemble learning

A portfolio case study of a team project from my Data Scientist training (Liora, 2026). Marketplace products are sorted into catalogue categories using both their text and their photo. This folder documents the project and my own part in it. It contains no data and no runnable code.

## Project objective

Assign each product listing to the right catalogue category, using its title, an optional description and a product photo.

The two inputs complement each other:

- The **same photo** can appear with different labels, so the image alone is not enough.
- The **title** can separate products that look alike in a photo.

The project tested whether combining language and appearance improves the category decision.

## Workflow

![Architecture](diagrams/architecture.svg)

*Illustrative diagram drawn for this portfolio.*

## My contributions

| Workstream | My role |
|---|---|
| [Workstream, e.g. Image classification] | [What you built or analysed, in one or two sentences] |
| [Workstream, e.g. Evaluation] | [What you tested and what you found] |
| [Workstream, e.g. Presentation] | [What you prepared for the final presentation] |

## Results (team result)

The final submission candidate combines **five models**: three text classifiers and two image classifiers.

| Metric | Score |
|---|---|
| Macro F1 | **90.113%** |
| Accuracy | 90.978% |
| Weighted F1 | 90.954% |

- Measured with **internal cross-fitting** (out-of-fold predictions), not on the hidden test labels.
- Adding the **original-language text classifier** gained **0.320 macro-F1 points** over a four-model blend fitted under the same settings.
- Predictions were also produced for the hidden test set; its labels are not available, so no official test score is claimed.

## Technical approach

| Branch | Models |
|---|---|
| Text: title + description | DistilBERT, two LinearSVC classifiers (one on the original-language text) |
| Image: product photo | CLIP features + XGBoost, EfficientNet |
| Fusion | The five sets of class scores are combined into one category decision |

- **Validation:** every model produces out-of-fold scores, so the fusion step only learns from predictions on products the models did not train on.
- **Fusion:** the scores are combined at the prediction level, so each model can be trained, tuned and replaced on its own.
- **Evaluation:** macro F1 as the main metric, so rare categories count as much as common ones; accuracy and weighted F1 alongside.

![Fusion pipeline](diagrams/fusion_pipeline.svg)

## Engineering decisions

- Fuse at the **prediction level** rather than inside one network, so different model types can be mixed and each model's added value can be measured.
- Train the fusion on **out-of-fold scores** to avoid trusting overconfident models.
- Use **macro F1** because the categories have very different sizes.
- Keep a model on the **original-language text**, because translation can lose brand names and product terms.
- Compare blends **fitted under the same settings**, so a model's contribution is measured fairly.

## Team collaboration and attribution

This was a team project. [Name the parts your teammates built, e.g. "Teammates developed the DistilBERT and LinearSVC text models and the initial fusion stage."] The five-model submission is a shared team result, not my individual achievement.

## Technologies used in my work

| Area | Tools and methods |
|---|---|
| [Area, e.g. Image modelling] | [e.g. PyTorch, EfficientNet, CLIP, XGBoost] |
| [Area, e.g. Evaluation] | [e.g. scikit-learn, macro F1, confusion matrices] |
| Collaboration | Git, GitHub |

## Further reading

- [Methodology](docs/methodology.md): problem, models, cross-fitting and evaluation
- [Technical decisions](docs/technical_decisions.md): trade-offs behind the design
- [Lessons learned](docs/lessons_learned.md): what I would keep and change
- [Validation strategy](diagrams/validation_strategy.svg): how out-of-fold scores are produced

## Confidentiality and scope

This case study was written independently for portfolio purposes. It includes no project code, data, data samples, product images, prediction files or trained models, and no other team members' materials. The figures above are internal team results from cross-fitting; they are not independently verified, and the test labels are hidden. Diagrams explain general concepts and do not reproduce the original implementation.
