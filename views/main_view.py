import dearpygui.dearpygui as dpg
from views.themes import create_theme_imgui_default, create_theme_imgui_dark, create_theme_imgui_light

class MainView:

    def create_view(self):
        with dpg.window(tag="main_window"):
            with dpg.menu_bar():
                with dpg.menu(label="Theme"):
                    dpg.add_radio_button(items=["Default", "Dark", "Light"], default_value="Default",
                                         callback=self._change_global_theme)

            with dpg.table(header_row=False, resizable=False, width=-1, height=-60):
                dpg.add_table_column(init_width_or_weight=50)
                dpg.add_table_column(init_width_or_weight=50)
                with dpg.table_row():
                    with dpg.table_cell():
                        with dpg.child_window(height=-50, width=-1, border=False):
                            with dpg.child_window(height=110, width=-1, border=True):
                                dpg.add_text("Sex")
                                dpg.add_separator()
                                dpg.add_radio_button(items=["Male", "Female"], default_value="Male", tag="sex_radio")
                            with dpg.child_window(height=140, width=-1, border=True):
                                dpg.add_text("Class")
                                dpg.add_separator()
                                dpg.add_radio_button(items=["First", "Second", "Third"], default_value="First",
                                                     tag="class_radio")
                            with dpg.child_window(height=140, width=-1, border=True):
                                dpg.add_text("Embark")
                                dpg.add_separator()
                                dpg.add_radio_button(items=["Cherbourg", "Queenstown", "Southampton"],
                                                     default_value="Cherbourg", tag="embark_radio")

                    with dpg.table_cell():
                        with dpg.child_window(height=80, width=-1, border=True):
                            dpg.add_text("Age")
                            dpg.add_separator()
                            dpg.add_slider_int(default_value=50, min_value=1, max_value=100, width=-1, tag="age_slider")
                        with dpg.child_window(height=80, width=-1, border=True):
                            dpg.add_text("Number of family members and/or partners")
                            dpg.add_separator()
                            dpg.add_slider_int(default_value=0, min_value=0, max_value=8, width=-1, tag="sibsp_slider")
                        with dpg.child_window(height=80, width=-1, border=True):
                            dpg.add_text("Number of parents and/or children")
                            dpg.add_separator()
                            dpg.add_slider_int(default_value=0, min_value=0, max_value=6, width=-1, tag="parch_slider")
                        with dpg.child_window(height=80, width=-1, border=True):
                            dpg.add_text("Ticket price")
                            dpg.add_separator()
                            dpg.add_slider_int(default_value=0, min_value=0, max_value=500, width=-1, tag="fare_slider")
                        with dpg.group(horizontal=True):
                            dpg.add_text("Prediction: ", tag="prediction_label")
                            dpg.add_text(tag="prediction")
                        with dpg.group(horizontal=True):
                            dpg.add_text("Probability: ")
                            dpg.add_text(tag="probability")
            dpg.add_button(label="Make Prediction", width=-1, height=-1, tag="prediction_button")

        self._init_font()
        self._init_theme()

    @staticmethod
    def _init_theme():
        dpg.bind_theme(create_theme_imgui_default())

    @staticmethod
    def _init_font():
        with dpg.font_registry():
            default_font = dpg.add_font("resources/Inter-Medium.ttf", 20, tag="default_font")
            big_font = dpg.add_font("resources/Inter-Medium.ttf", 24, tag="big_font")
            big_bold_font = dpg.add_font("resources/Inter-Bold.ttf", 24, tag="big_bold_font")

        dpg.bind_font(default_font)
        dpg.bind_item_font(item="prediction_label", font=big_font)
        dpg.bind_item_font(item="prediction", font=big_bold_font)

    @staticmethod
    def _change_global_theme(_sender, value):
        if value == "Default":
            dpg.bind_theme(create_theme_imgui_default())
        elif value == "Dark":
            dpg.bind_theme(create_theme_imgui_dark())
        elif value == "Light":
            dpg.bind_theme(create_theme_imgui_light())
