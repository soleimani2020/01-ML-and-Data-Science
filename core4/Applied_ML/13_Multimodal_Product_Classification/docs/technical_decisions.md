# Technical decisions

## Combine text and image

The two inputs fail in different situations. One photo can belong to several categories, while a title often names the product type directly. Products that look alike can be separated by their text, and vague titles can be helped by the photo. Combining both is the point of the project.

## Fuse at the prediction level

Each model outputs one score per category, and the scores are combined afterwards, instead of merging text and image inside one large network.

- Each model can be trained, tuned and replaced on its own.
- Different model types (transformers, linear models, gradient-boosted trees) can be mixed.
- It is easy to measure what each model adds.

## Train the fusion on out-of-fold scores

If the fusion learned from scores that models produced on their own training data, it would trust overconfident models too much. Out-of-fold scores (cross-fitting) give the fusion an honest view of how each model behaves on unseen products.

## Use macro F1 as the main metric

The categories have very different sizes. Accuracy can look good while rare categories are mostly wrong. Macro F1 averages the F1 score of every category, so each one counts equally.

## Keep a model on the original-language text

Translation can lose brand names, product terms and spelling patterns. A LinearSVC trained on the original text keeps that information. Under the same blend settings, adding it raised macro F1 by **0.320 points** (four models compared with five).

## Report internal results honestly

The test labels are hidden. The reported figures come from internal cross-fitting, and they are presented as such, not as an official test score.
