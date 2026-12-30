# Diabetes Prediction: automated tests

Pytest tests for the Flask app in `Diabetes-prediction deployed/`, run by GitHub
Actions on every push and pull request. This is a QA addition. The original
model, dataset and application belong to their original authors.

## What is covered

- The home page loads and shows all eight input fields.
- A valid form returns the correct message for a negative and a positive result.
- The model receives exactly eight features in the expected order.

The model is replaced with a mock, so these tests check the web app, not the
accuracy of the model.

## Run locally

From the repository root:

```bash
python -m pip install -r requirements-test.txt
python -m pytest -v
```

## Issues found

1. `requirements.txt` cannot be installed: Flask 2.2.5 needs `itsdangerous` 2.0
   or newer, but the file pins 1.1.0.
2. The `app.py` in the repository root has no `templates/` folder next to it, so
   its pages fail with `TemplateNotFound`. The tests use the copy in
   `Diabetes-prediction deployed/`, which has the templates.
3. The app does not validate input. Empty or non-numeric values cause a server
   error instead of a clear message.
