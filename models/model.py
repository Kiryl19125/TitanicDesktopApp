import pickle
from dataclasses import dataclass

@dataclass
class DataFrame:
    pclass: int
    age: int
    sibsp: int
    parch: int
    fare: int
    embark: int
    sex: int

class Model:

    def __init__(self, model_path: str):
        self._ml_model = pickle.load(open(model_path, "rb"))

    def make_prediction(self, df: DataFrame) -> tuple[str, float]:
        data = [[df.pclass, df.age, df.sibsp, df.parch, df.fare, df.embark, df.sex, df.sex]]

        survival = self._ml_model.predict(data)
        confidence = self._ml_model.predict_proba(data)

        if survival[0] == 1:
            prediction = "Yes"
        else:
            prediction = "No"

        probability = round(confidence[0][survival[0]] * 100, 2)

        return prediction, probability

