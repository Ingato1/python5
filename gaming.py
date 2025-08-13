class Smartphone:
    """
    Represents a generic smartphone.
    This class demonstrates encapsulation with its attributes and methods.
    """
    def __init__(self, brand, model, storage_gb):
        """
        Constructor to initialize a new Smartphone object.
        Args:
            brand (str): The brand of the phone (e.g., 'Google', 'Apple').
            model (str): The specific model name (e.g., 'Pixel 8', 'iPhone 15').
            storage_gb (int): The storage capacity in gigabytes.
        """
        self._brand = brand  # Using a single underscore for protected attributes
        self._model = model
        self._storage_gb = storage_gb
        self._is_on = False

    def power_on(self):
        """Turns the phone on."""
        if not self._is_on:
            print(f"The {self._brand} {self._model} is powering on.")
            self._is_on = True
        else:
            print(f"The {self._brand} {self._model} is already on.")

    def make_call(self, number):
        """Makes a call to a given number."""
        if self._is_on:
            print(f"Calling {number} from the {self._model}.")
        else:
            print("Cannot make a call, the phone is off.")

    def get_info(self):
        """Prints the details of the smartphone."""
        return (f"Brand: {self._brand}\n"
                f"Model: {self._model}\n"
                f"Storage: {self._storage_gb}GB")

# --------------------
# Inherited Class: GamingSmartphone
# This class inherits from Smartphone and adds its own specific features.
# --------------------
class GamingSmartphone(Smartphone):
    """
    Represents a specialized gaming smartphone.
    This class inherits from Smartphone and adds gaming-specific features.
    """
    def __init__(self, brand, model, storage_gb, refresh_rate_hz):
        """
        Constructor for a GamingSmartphone, calling the parent's constructor.
        Args:
            refresh_rate_hz (int): The screen refresh rate in Hertz.
        """
        # Call the constructor of the parent class (Smartphone)
        super().__init__(brand, model, storage_gb)
        self.refresh_rate_hz = refresh_rate_hz
        self._game_mode = False

    def toggle_game_mode(self):
        """Toggles a special gaming mode on and off."""
        self._game_mode = not self._game_mode
        state = "on" if self._game_mode else "off"
        print(f"Gaming mode is now {state} on the {self._model}.")

    def get_info(self):
        """
        Overrides the parent's get_info() method to add gaming details.
        This is an example of polymorphism.
        """
        # Get the standard info from the parent class
        standard_info = super().get_info()
        return (f"{standard_info}\n"
                f"Refresh Rate: {self.refresh_rate_hz}Hz\n"
                f"Gaming Mode: {'On' if self._game_mode else 'Off'}")

# Example Usage for Assignment 1
print("--- Assignment 1: Smartphone Class ---")
my_phone = Smartphone("Google", "Pixel 8", 128)
gaming_phone = GamingSmartphone("ASUS", "ROG Phone 7", 512, 165)

# Demonstrate methods from the base class
my_phone.power_on()
my_phone.make_call("555-1234")
print("\n" + my_phone.get_info())

print("\n-------------------------------\n")

# Demonstrate inherited and new methods on the GamingSmartphone
gaming_phone.power_on()
gaming_phone.make_call("555-5678")
gaming_phone.toggle_game_mode()
gaming_phone.toggle_game_mode()
print("\n" + gaming_phone.get_info())
print("\n")


# ==============================================================================
# Activity 2: Polymorphism Challenge! 
# This section demonstrates polymorphism using a base class and multiple
# subclasses with a shared method name but different implementations.
# ==============================================================================

# --------------------
# Base Class: Vehicle
# --------------------
class Vehicle:
    """A generic vehicle with a default move action."""
    def move(self):
        """Defines the default move behavior."""
        print("A vehicle is moving...")

# --------------------
# Subclasses with unique move() methods
# --------------------
class Car(Vehicle):
    """A car moves by driving."""
    def move(self):
        """Overrides the move() method for a Car."""
        print("The car is driving ")

class Plane(Vehicle):
    """A plane moves by flying."""
    def move(self):
        """Overrides the move() method for a Plane."""
        print("The plane is flying ")

class Boat(Vehicle):
    """A boat moves by sailing."""
    def move(self):
        """Overrides the move() method for a Boat."""
        print("The boat is sailing ")

# --------------------
# Polymorphism in action
# --------------------
print("--- Activity 2: Polymorphism Challenge ---")

# Create a list of different vehicle objects
vehicles = [Car(), Plane(), Boat(), Car()]

# Loop through the list and call the same 'move()' method on each object.
# The correct 'move()' implementation is automatically selected based on the object's type.
for vehicle in vehicles:
    vehicle.move()
