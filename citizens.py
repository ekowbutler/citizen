class Citizen:
    #this runs when a new citizen is created
    def __init__(self, name: str, age: int, address: str):
        self._name = name
        self._age = int(age)
        self._address = address

    # getters reads the information or attributes
    def get_name(self):
        return self._name

    def get_age(self):
        return self._age

    def get_address(self):
        return self._address

    # setters modifies the information or attributes
    def set_name(self, name):
        self._name = name

    def set_age(self, age):
        self._age = int(age)

    def set_address(self, address):
        self._address = address

    def __repr__(self):
        return f"Citizen(name={self._name!r}, age={self._age}, address={self._address!r})"


class FamilyCitizen(Citizen):
    def __init__(self, name: str, age: int, address: str, count_of_family_members: int):
        super().__init__(name, age, address)
        self._count_of_family_members = int(count_of_family_members)

    # getters and setters for family
    def get_count_of_family_members(self):
        return self._count_of_family_members

    def set_count_of_family_members(self, count):
        self._count_of_family_members = int(count)

    # != : matching based on address (they are NOT equal if addresses differ)
    def __ne__(self, other):
        if not isinstance(other, FamilyCitizen):
            return True
        return self.get_address() != other.get_address()

    # >= : compare by age
    def __ge__(self, other):
        if not isinstance(other, FamilyCitizen):
            return NotImplemented
        return self.get_age() >= other.get_age()

    def __repr__(self):
        return (f"FamilyCitizen(name={self._name!r}, age={self._age}, address={self._address!r}, "
                f"family_members={self._count_of_family_members})")


class EconomicCitizen(Citizen):
    def __init__(self, name: str, age: int, address: str, net_worth: float):
        super().__init__(name, age, address)
        self._net_worth = float(net_worth)

    def get_net_worth(self):
        return self._net_worth

    def set_net_worth(self, nw):
        self._net_worth = float(nw)

    # + : sum net worths (returns numeric sum)
    def __add__(self, other):
        if isinstance(other, EconomicCitizen):
            return self.get_net_worth() + other.get_net_worth()
        if isinstance(other, (int, float)):
            return self.get_net_worth() + float(other)
        return NotImplemented

    # < : compare by net worth
    def __lt__(self, other):
        if not isinstance(other, EconomicCitizen):
            return NotImplemented
        return self.get_net_worth() < other.get_net_worth()

    def __repr__(self):
        return (f"EconomicCitizen(name={self._name!r}, age={self._age}, address={self._address!r}, "
                f"net_worth={self._net_worth})")
