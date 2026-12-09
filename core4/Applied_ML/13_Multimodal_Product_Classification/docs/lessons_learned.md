# Lessons learned

> These are starting points. Edit them so they reflect your own experience on the project.

1. **Two weak signals can make a strong one.** Text and images make different mistakes, so combining them helps most on exactly the products each one finds hard.
2. **A small model can still add value.** A simple LinearSVC on the original-language text improved the blend by 0.320 macro-F1 points, because it carried information the other models did not.
3. **Validation design matters as much as the models.** Training the fusion on out-of-fold scores was needed to get honest, comparable results.
4. **Choose the metric for the problem.** With many categories of very different sizes, macro F1 showed weaknesses that accuracy would have hidden.
5. **Compare like with like.** A model's contribution is only clear when blends are fitted under the same settings.
6. **Teamwork needs clear interfaces.** Agreeing that every model delivers class scores in the same format made it possible to combine work from different people.
