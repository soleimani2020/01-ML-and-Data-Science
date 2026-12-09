# Methodology

## Problem

Each product has a title, an optional description and one photo. The goal is to predict the product's **catalogue category**. It is a multi-class classification problem with two input types: text and image.

## Data

- **Text:** a short title for every product, and a description that is often missing.
- **Image:** one photo per product.
- **Classes:** many categories of different sizes, so some categories are much rarer than others.

## Models

Each model produces a score for every category.

| Input | Model | Idea |
|---|---|---|
| Text | DistilBERT | A compact transformer that reads the words in context |
| Text | LinearSVC | A fast linear classifier on TF-IDF word features |
| Text | LinearSVC, original language | The same idea on the text before translation, keeping wording that translation can lose |
| Image | CLIP + XGBoost | Image features from CLIP, classified with gradient-boosted trees |
| Image | EfficientNet | A convolutional network trained on the product photos |

## Validation: cross-fitting

![Validation strategy](../diagrams/validation_strategy.svg)

To combine the models fairly, every model needs scores for products it has **not** seen during training:

1. The training data is split into folds.
2. Each model is trained on all folds but one and predicts the held-out fold.
3. After every fold has been held out once, each product has an **out-of-fold** score from every model.
4. The fusion step learns from these out-of-fold scores, so it never sees a score from a model that trained on the same product.

## Fusion

The five sets of class scores are combined into one final decision per product. Because the fusion is learned on out-of-fold scores, the reported scores are not inflated by models that memorised their training data.

## Evaluation

- **Macro F1** is the main metric: it gives every category the same weight, so rare categories count as much as common ones.
- **Accuracy** and **weighted F1** are reported alongside it.
- The gain from each model is measured by comparing blends fitted under the same settings, for example four models against five.
