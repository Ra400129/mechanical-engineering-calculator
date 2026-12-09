# Mechanical Engineering Calculator

A beginner-friendly Python command-line project for common strength-of-materials calculations.

## Features

1. Normal stress: `sigma = F / A`
2. Axial strain: `epsilon = delta_L / L`
3. Young's modulus: `E = sigma / epsilon`
4. Maximum torsional shear stress for a **solid circular shaft**: `tau_max = 16T / (pi d^3)`

## Requirements

- Python 3.8 or newer
- No external libraries are required

## Run the program

Open a terminal in this folder and run:

```bash
python main.py
```

On some systems, use:

```bash
python3 main.py
```

## Units

Use SI units consistently:

- Force: newtons (N)
- Area: square metres (m²)
- Length and extension: metres (m)
- Torque: newton-metres (N·m)
- Diameter: metres (m)
- Stress and Young's modulus: pascals (Pa)

The program also displays stress in MPa and Young's modulus in GPa.

## Example

For a tensile force of 10,000 N and an area of 0.001 m²:

` sigma = 10,000 / 0.001 = 10,000,000 Pa = 10 MPa `

## Limitations

This is an educational starter project, not a certified engineering design tool. Check assumptions, units, boundary conditions, and applicable standards before using any result in a real design.

## Contributing

Suggestions, bug reports, documentation improvements, and tests are welcome. Please describe the change clearly when opening an issue or pull request.

## License

MIT
