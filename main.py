"""Simple mechanical engineering calculator.

Calculations included:
- Normal stress: sigma = F / A
- Axial strain: epsilon = delta_L / L
- Young's modulus: E = sigma / epsilon
- Circular shaft torsional shear stress: tau_max = 16*T / (pi*d^3)

All inputs use SI units:
force in N, area in m², length in m, torque in N·m, diameter in m.
"""

import math


def positive_number(prompt: str) -> float:
    """Read a positive numeric value from the user."""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a value greater than zero.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def normal_stress(force: float, area: float) -> float:
    return force / area


def axial_strain(extension: float, original_length: float) -> float:
    return extension / original_length


def young_modulus(stress: float, strain: float) -> float:
    if strain == 0:
        raise ValueError("Strain cannot be zero.")
    return stress / strain


def torsional_shear_stress(torque: float, diameter: float) -> float:
    return (16 * torque) / (math.pi * diameter**3)


def show_menu() -> None:
    print("\n=== Mechanical Engineering Calculator ===")
    print("1. Normal stress (sigma = F/A)")
    print("2. Axial strain (epsilon = delta_L/L)")
    print("3. Young's modulus (E = sigma/epsilon)")
    print("4. Maximum torsional shear stress (solid circular shaft)")
    print("0. Exit")


def main() -> None:
    while True:
        show_menu()
        choice = input("Choose an operation: ").strip()

        try:
            if choice == "1":
                force = positive_number("Force (N): ")
                area = positive_number("Cross-sectional area (m^2): ")
                result = normal_stress(force, area)
                print(f"Normal stress = {result:.3f} Pa ({result / 1e6:.3f} MPa)")

            elif choice == "2":
                extension = positive_number("Extension (m): ")
                length = positive_number("Original length (m): ")
                result = axial_strain(extension, length)
                print(f"Axial strain = {result:.6e} (dimensionless)")

            elif choice == "3":
                stress = positive_number("Normal stress (Pa): ")
                strain = positive_number("Axial strain (dimensionless): ")
                result = young_modulus(stress, strain)
                print(f"Young's modulus = {result:.3e} Pa ({result / 1e9:.3f} GPa)")

            elif choice == "4":
                torque = positive_number("Torque (N.m): ")
                diameter = positive_number("Shaft diameter (m): ")
                result = torsional_shear_stress(torque, diameter)
                print(
                    f"Maximum shear stress = {result:.3f} Pa "
                    f"({result / 1e6:.3f} MPa)"
                )

            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Unknown option. Choose 0, 1, 2, 3, or 4.")

        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
