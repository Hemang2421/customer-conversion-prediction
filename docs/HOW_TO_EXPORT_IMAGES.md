# How to export images for the README

1. Run the notebook in `notebooks/`.
2. For each important figure, save it into `images/` with a clean name.

Suggested names:
- eda_previous_purchases.png
- eda_email_clicks.png
- eda_adspend.png
- eda_time_on_site.png
- roc_logistic.png
- roc_xgboost.png
- xgb_feature_importance.png

In matplotlib:
```python
plt.savefig("images/roc_xgboost.png", dpi=300, bbox_inches="tight")
```
