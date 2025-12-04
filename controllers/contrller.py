import dearpygui.dearpygui as dpg
from views.main_view import MainView
from models.model import Model, DataFrame

class Controller:

    sex_d = {"Female": 0, "Male": 1}
    pclass_d = {"First": 0, "Second": 1, "Third": 2}
    embark_d = {"Cherbourg": 0, "Queenstown": 1, "Southampton": 2}

    def __init__(self, model: Model, view: MainView):
        self._model = model
        self._view = view

    def init_view(self):
        self._view.create_view()
        dpg.set_item_callback(item="prediction_button", callback=self.make_prediction)

    def make_prediction(self):

        pclass_radio = self.pclass_d[dpg.get_value(item="class_radio")]
        age_slider = dpg.get_value(item="age_slider")
        sibsp_slider = dpg.get_value(item="sibsp_slider")
        parch_slider = dpg.get_value(item="parch_slider")
        fare_slider = dpg.get_value(item="fare_slider")
        embark_radio = self.embark_d[dpg.get_value(item="embark_radio")]
        sex_radio = self.sex_d[dpg.get_value(item="sex_radio")]

        df = DataFrame(pclass=pclass_radio, age=age_slider, sibsp=sibsp_slider,
                       parch=parch_slider, fare=fare_slider, embark=embark_radio,
                       sex=sex_radio)

        prediction, probability = self._model.make_prediction(df)

        if prediction == "Yes":
            dpg.configure_item(item="prediction", color=(0, 255, 0))
        elif prediction == "No":
            dpg.configure_item(item="prediction", color=(255, 0, 0))

        dpg.set_value(item="prediction", value=prediction)
        dpg.set_value(item="probability", value=probability)
