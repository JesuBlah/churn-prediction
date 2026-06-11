import joblib

model = joblib.load(
    "models/model.pkl"
)


def predict(
    age,
    spend,
    calls,
    months
):

    result = model.predict(
        [[
            age,
            spend,
            calls,
            months
        ]]
    )

    return (
        "Will Leave"
        if result[0]
        else
        "Stay"
    )