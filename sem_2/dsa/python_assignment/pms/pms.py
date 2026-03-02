import math;
import datetime;
import uuid;
import shutil;
from typing import TypedDict, Optional
import json

#------------------------------ 1 ----------------------------------------
# -------------------- Property Management System ------------------------
# The goal of this script is to enable the noting of expenses on a given
# property and save them in a relational easy to  understand , the data is
# saved in JSON format inside pms.json file.
# ------------------------------------------------------------------------

# Exodnse type definition
class Expense(TypedDict):
    id: uuid.UUID;
    note: str;
    date: datetime.datetime;
    amount: float;
    receipted: bool;

# Prpoerty Type definition
class Property(TypedDict):
    id: uuid.UUID;
    name: str;
    expenses: list[Expense];

#main pms logic class
class PMS:
    #constructor Function
    def __init__(self) -> None:
        run = True
        while run:
            self.print_divider("=", "Property Management System")
            self.print_divider("-")
            self.print_divider("=")
            print("\nChoose Action;")
            print("\n1. Register New Property;\n2. Create New Expense;\n3. View Property")
            choice = int(input("Enter Choice: "))

            match choice:
                case 1: # create ew property
                    _property = self.create_property();
                    data = self.read_from_json();
                    data[_property["id"]] = _property;
                    self.write_to_json(data)

                case 2: # create new expense in property
                    property_id = input("Enter Property ID: ");
                    _expense = self.create_new_expense();
                    data: dict[str, Property] = self.read_from_json();

                    data[property_id]["expenses"].append(_expense);
                    self.write_to_json(data);

                case 3: # view property and its expenses
                    property_id = input("Enter Property ID: ");
                    data: dict[str, Property] = self.read_from_json();
                    _property = data[property_id]
                    print(_property)
                case _: # fallback case
                    raise ValueError("Invalid Input");

            self.print_divider("-")
            self.print_divider("=")


    def print_divider(self, divider: str, label=None) -> None:
        [cols, _] = self.get_terminal_dimensions()
        if label:
            label_length = len(label);
            new_col_len = cols - label_length;
            for i in range(new_col_len):
                if i == 0:
                    print(f"\n{divider}", end="")

                if i == (new_col_len / 2) - 1:
                    print(f"{label}", end="")
                print(f"{divider}", end="")
            return None

        for i in range(cols):
            if i == 0:
                print(f"\n{divider}", end="")
            print(f"{divider}", end="");

    def get_terminal_dimensions(self) -> [int, int]:
        try:
            size = shutil.get_terminal_size() # get terminal dimensions from shutil package
            return [size.columns, size.lines]
        except OSError:
            return [80, 24]  # Default to 80 columns and 24 lines

    def write_to_json(self, data: dict) -> None:
        with open('data.json', "w") as file:
            json.dump(data, file, indent=4)

    def read_from_json(self) -> dict:
        with open('data.json', "r") as file:
            data = json.load(file)
            return data

    def create_property(self) -> Property:
        _name = input("Enter New Property Name: ");
        property: Property = {"id": str(uuid.uuid4()), "name": _name, "expenses": []}
        return property

    def create_new_expense(self) -> Expense:
        _note = input("Enter New Expense Note: ");
        _date = datetime.datetime.now().isoformat()
        _amount = float(input("Enter New Expense Amount: "));
        _receipted:bool;
        receipt_prompt = input("Did you get a receipt (y/Y/yes | n/N/no): ")

        if (receipt_prompt == "y" or receipt_prompt == "Y" or receipt_prompt == "yes"):
            _receipted = True;
        elif (receipt_prompt == "n" or receipt_prompt == "no"):
            _receipted = False;
        else:
            raise ValueError("Invalid Input");

        expense: Expense = {"id": str(uuid.uuid4()), "note": _note, "date": _date, "amount": _amount,
                            "receipted": _receipted}

        return expense


payment_management_system = PMS()

