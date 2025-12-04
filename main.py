import dearpygui.dearpygui as dpg
from controllers.contrller import Controller
from models.model import Model
from views.main_view import MainView

model = Model(model_path="ml_models/model.h5")
view = MainView()
controller = Controller(model, view)

def main():

    dpg.create_context()

    controller.init_view()

    dpg.create_viewport(title="Titanic", width=800, height=500, resizable=False)
    dpg.setup_dearpygui()
    dpg.show_viewport()
    dpg.set_primary_window("main_window", True)

    while dpg.is_dearpygui_running():
        dpg.render_dearpygui_frame()

    dpg.destroy_context()

if __name__ == '__main__':
    main()