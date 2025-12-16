import sys, os
from PyQt5 import QtWidgets, QtCore
from PyQt5.QtWidgets import QMessageBox, QApplication, QMainWindow, QListWidgetItem
from citizens import FamilyCitizen, EconomicCitizen

FAMILY_FILE = "family_citizens.txt"
ECON_FILE = "economic_citizens.txt"


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Citizen Manager")
        self.setGeometry(200, 200, 600, 360)

        # In-memory lists
        self.family_citizen_li = []
        self.economic_citizen_li = []

        # Widgets
        self.typeCombo = QtWidgets.QComboBox(self)
        self.typeCombo.setGeometry(20, 20, 150, 25)
        self.typeCombo.addItems(["Family", "Economic"])

        self.nameLabel = QtWidgets.QLabel("Name:", self)
        self.nameLabel.setGeometry(20, 60, 80, 20)
        self.nameEdit = QtWidgets.QLineEdit(self)
        self.nameEdit.setGeometry(120, 60, 200, 20)

        self.ageLabel = QtWidgets.QLabel("Age:", self)
        self.ageLabel.setGeometry(20, 95, 80, 20)
        self.ageEdit = QtWidgets.QLineEdit(self)
        self.ageEdit.setGeometry(120, 95, 200, 20)

        self.addressLabel = QtWidgets.QLabel("Address:", self)
        self.addressLabel.setGeometry(20, 130, 80, 20)
        self.addressEdit = QtWidgets.QLineEdit(self)
        self.addressEdit.setGeometry(120, 130, 200, 20)

        self.extraLabel = QtWidgets.QLabel("Family Members / Net Worth:", self)
        self.extraLabel.setGeometry(20, 165, 200, 20)
        self.extraEdit = QtWidgets.QLineEdit(self)
        self.extraEdit.setGeometry(220, 165, 100, 20)

        self.addButton = QtWidgets.QPushButton("Add", self)
        self.addButton.setGeometry(20, 200, 80, 30)
        self.addButton.clicked.connect(self.add_citizen)

        self.smallestFamilyBtn = QtWidgets.QPushButton("Smallest Family Citizens", self)
        self.smallestFamilyBtn.setGeometry(120, 200, 180, 30)
        self.smallestFamilyBtn.clicked.connect(self.show_smallest_family)

        self.minNetLabel = QtWidgets.QLabel("Minimum Net Worth:", self)
        self.minNetLabel.setGeometry(320, 60, 150, 20)
        self.minNetEdit = QtWidgets.QLineEdit(self)
        self.minNetEdit.setGeometry(450, 60, 120, 20)

        self.printEconomicBtn = QtWidgets.QPushButton("Print Economic", self)
        self.printEconomicBtn.setGeometry(320, 95, 120, 30)
        self.printEconomicBtn.clicked.connect(self.print_economic_above_min)

        self.listWidget = QtWidgets.QListWidget(self)
        self.listWidget.setGeometry(320, 140, 260, 180)

        # Load data from files
        self.load_data()

    def load_data(self):
        # family
        if os.path.exists(FAMILY_FILE):
            with open(FAMILY_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    parts = [p.strip() for p in line.split(",")]
                    if len(parts) >= 4:
                        name, age, address, members = parts[:4]
                        try:
                            fc = FamilyCitizen(name, int(age), address, int(members))
                            self.family_citizen_li.append(fc)
                        except Exception as e:
                            print("Error parsing family line:", line, e)

        # economic
        if os.path.exists(ECON_FILE):
            with open(ECON_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    parts = [p.strip() for p in line.split(",")]
                    if len(parts) >= 4:
                        name, age, address, net = parts[:4]
                        try:
                            ec = EconomicCitizen(name, int(age), address, float(net))
                            self.economic_citizen_li.append(ec)
                        except Exception as e:
                            print("Error parsing econ line:", line, e)

    def add_citizen(self):
        ctype = self.typeCombo.currentText()
        name = self.nameEdit.text().strip()
        age_text = self.ageEdit.text().strip()
        address = self.addressEdit.text().strip()
        extra = self.extraEdit.text().strip()

        if not name or not age_text or not address or not extra:
            QMessageBox.warning(self, "Missing data", "Please fill all fields.")
            return

        try:
            age = int(age_text)
        except ValueError:
            QMessageBox.warning(self, "Bad input", "Age must be an integer.")
            return

        if ctype == "Family":
            try:
                members = int(extra)
            except ValueError:
                QMessageBox.warning(self, "Bad input", "Family members must be an integer.")
                return

            fc = FamilyCitizen(name, age, address, members)
            self.family_citizen_li.append(fc)

            # append to file
            with open(FAMILY_FILE, "a", encoding="utf-8") as f:
                f.write(f"{name},{age},{address},{members}\n")

            QMessageBox.information(self, "Added", f"Family citizen {name} added.")

        else:  # Economic
            try:
                net = float(extra)
            except ValueError:
                QMessageBox.warning(self, "Bad input", "Net worth must be a number.")
                return

            ec = EconomicCitizen(name, age, address, net)
            self.economic_citizen_li.append(ec)

            with open(ECON_FILE, "a", encoding="utf-8") as f:
                f.write(f"{name},{age},{address},{net}\n")

            QMessageBox.information(self, "Added", f"Economic citizen {name} added.")

        # clear fields
        self.nameEdit.clear()
        self.ageEdit.clear()
        self.addressEdit.clear()
        self.extraEdit.clear()

    def show_smallest_family(self):
        if not self.family_citizen_li:
            QMessageBox.information(self, "No data", "No family citizens loaded.")
            return

        smallest = min(self.family_citizen_li, key=lambda x: x.get_count_of_family_members())

        QMessageBox.information(
            self,
            "Smallest Family Citizen",
            f"{smallest.get_name()} — Members: {smallest.get_count_of_family_members()}\n"
            f"Age: {smallest.get_age()}\nAddress: {smallest.get_address()}"
        )

    def print_economic_above_min(self):
        self.listWidget.clear()
        min_text = self.minNetEdit.text().strip()

        try:
            min_val = float(min_text)
        except ValueError:
            QMessageBox.warning(self, "Bad input", "Minimum Net Worth must be a number.")
            return

        found = False

        for ec in self.economic_citizen_li:
            if ec.get_net_worth() > min_val:
                found = True
                item = QListWidgetItem(
                    f"{ec.get_name()}, Age:{ec.get_age()}, Addr:{ec.get_address()}, Net:{ec.get_net_worth()}"
                )
                self.listWidget.addItem(item)

        if not found:
            QMessageBox.information(self, "No matches", f"No economic citizens with net worth > {min_val}.")


def main():
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
