import numpy as np


def valid_form():
    return {
        "pregnancies": "2",
        "glucose": "120",
        "bloodpressure": "70",
        "skinthickness": "20",
        "insulin": "80",
        "bmi": "28.5",
        "dpf": "0.45",
        "age": "32",
    }


def test_homepage_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    page = response.get_data(as_text=True)
    for field in valid_form():
        assert f'name="{field}"' in page


def test_negative_prediction_is_rendered(client, app_module):
    app_module.classifier.predict.return_value = np.array([0])

    response = client.post("/predict", data=valid_form())

    assert response.status_code == 200
    assert "You DON'T have diabetes" in response.get_data(as_text=True)
    app_module.classifier.predict.assert_called_once()


def test_model_receives_eight_features_in_expected_order(client, app_module):
    client.post("/predict", data=valid_form())

    received = app_module.classifier.predict.call_args.args[0]
    assert received.shape == (1, 8)
    assert received.tolist()[0] == [2, 120, 70, 20, 80, 28.5, 0.45, 32]


def test_positive_prediction_is_rendered(client, app_module):
    app_module.classifier.predict.return_value = np.array([1])

    response = client.post("/predict", data=valid_form())

    assert response.status_code == 200
    assert "You have DIABETES" in response.get_data(as_text=True)
