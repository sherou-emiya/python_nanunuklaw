from util.input_builder import InputBuilder
from factory.menu_factory import MenuFactory

def display_main_menu():
    print("[1] View Available Rates\n[2] Convert Money")
    choice = InputBuilder().set_prompt("Enter option number: ").set_type(int).set_options([1, 2]).build()
    MenuFactory().create_instance("view" if choice == 1 else "convert")