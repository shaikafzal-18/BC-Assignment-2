
import hashlib
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidSignature


# =====================================
# 1. SHA-256 HASH GENERATION
# =====================================

def generate_hash():
    print("\n===== SHA-256 HASH GENERATION =====")

    message = input("Enter a message: ")

    if not message.strip():
        print("Error: Message cannot be empty!")
        return

    # Generate SHA-256 hash
    hash_object = hashlib.sha256(message.encode("utf-8"))
    hash_value = hash_object.hexdigest()

    print("\nOriginal Message:", message)
    print("SHA-256 Hash:", hash_value)


# =====================================
# 2. DIGITAL SIGNATURE SYSTEM
# =====================================

class DigitalSignature:

    def __init__(self):
        self.private_key = None
        self.public_key = None
        self.signature = None
        self.signed_message = None

    def generate_keys(self):
        # Generate RSA public-private key pair
        self.private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048
        )

        self.public_key = self.private_key.public_key()

        self.signature = None
        self.signed_message = None

        print("\nPublic and Private Keys generated successfully!")

    def sign_message(self):
        print("\n===== CREATE DIGITAL SIGNATURE =====")

        if self.private_key is None:
            print("Please generate keys first!")
            return

        message = input("Enter message to sign: ")

        if not message.strip():
            print("Error: Message cannot be empty!")
            return

        message_bytes = message.encode("utf-8")

        # Sign message using private key
        self.signature = self.private_key.sign(
            message_bytes,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

        self.signed_message = message

        print("\nMessage signed successfully!")
        print("Original Message:", message)
        print("Digital Signature (Hex):")
        print(self.signature.hex())

    def verify_signature(self):
        print("\n===== VERIFY DIGITAL SIGNATURE =====")

        if self.public_key is None:
            print("Please generate keys first!")
            return

        if self.signature is None:
            print("No digital signature available!")
            return

        message = input("Enter message to verify: ")

        if not message.strip():
            print("Error: Message cannot be empty!")
            return

        try:
            # Verify using public key
            self.public_key.verify(
                self.signature,
                message.encode("utf-8"),
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )

            print("\nDigital Signature is VALID!")

        except InvalidSignature:
            print("\nDigital Signature is INVALID!")

    def menu(self):
        while True:
            print("\n===== DIGITAL SIGNATURE MENU =====")
            print("1. Generate Public-Private Keys")
            print("2. Sign a Message")
            print("3. Verify Digital Signature")
            print("4. Back to Main Menu")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.generate_keys()

            elif choice == "2":
                self.sign_message()

            elif choice == "3":
                self.verify_signature()

            elif choice == "4":
                break

            else:
                print("Invalid choice! Try again.")


# =====================================
# 3. VEHICLE REGISTRATION SYSTEM
# =====================================

class VehicleRegistration:

    def __init__(self):
        self.vehicles = {}

    def register_vehicle(self):
        print("\n===== REGISTER VEHICLE =====")

        number_plate = input(
            "Enter Vehicle Number Plate: "
        ).strip().upper()

        if not number_plate:
            print("Error: Number plate cannot be empty!")
            return

        # Check duplicate number plate
        if number_plate in self.vehicles:
            print("Error: Vehicle number plate already exists!")
            return

        owner = input("Enter Owner Name: ").strip()

        if not owner:
            print("Error: Owner name cannot be empty!")
            return

        model = input("Enter Vehicle Model: ").strip()

        if not model:
            print("Error: Vehicle model cannot be empty!")
            return

        # Store vehicle details in dictionary
        self.vehicles[number_plate] = {
            "owner": owner,
            "model": model
        }

        print("\nVehicle registered successfully!")

    def retrieve_vehicle(self):
        print("\n===== RETRIEVE VEHICLE DETAILS =====")

        number_plate = input(
            "Enter Vehicle Number Plate: "
        ).strip().upper()

        if not number_plate:
            print("Error: Number plate cannot be empty!")
            return

        if number_plate in self.vehicles:

            vehicle = self.vehicles[number_plate]

            print("\nVehicle Details Found!")
            print("-----------------------------")
            print("Number Plate:", number_plate)
            print("Owner Name:", vehicle["owner"])
            print("Vehicle Model:", vehicle["model"])
            print("-----------------------------")

        else:
            print("\nError: Vehicle number plate not found!")

    def menu(self):
        while True:
            print("\n===== VEHICLE REGISTRATION MENU =====")
            print("1. Register Vehicle")
            print("2. Retrieve Vehicle Details")
            print("3. Back to Main Menu")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.register_vehicle()

            elif choice == "2":
                self.retrieve_vehicle()

            elif choice == "3":
                break

            else:
                print("Invalid choice! Try again.")


# =====================================
# 4. MAIN MENU
# =====================================

def main():

    digital_signature = DigitalSignature()
    vehicle_system = VehicleRegistration()

    while True:

        print("\n======================================")
        print(" CRYPTOGRAPHY AND BLOCKCHAIN SYSTEM")
        print("======================================")
        print("1. Generate SHA-256 Hash")
        print("2. Digital Signature")
        print("3. Vehicle Registration System")
        print("4. Exit")
        print("======================================")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            generate_hash()

        elif choice == "2":
            digital_signature.menu()

        elif choice == "3":
            vehicle_system.menu()

        elif choice == "4":
            print("\nThank you for using the application!")
            print("Program terminated successfully.")
            break

        else:
            print("\nInvalid choice! Please enter 1-4.")


# =====================================
# PROGRAM EXECUTION
# =====================================

if __name__ == "__main__":
    main()
