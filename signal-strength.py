"""Antenna range calculations.

Based on Mike Aben's work (https://www.youtube.com/watch?v=hVd-WhL4tZ8)
"""
import argparse
from math import sqrt


def main():
    parser = argparse.ArgumentParser(description="Compute antenna signal strength.")
    parser.add_argument("dist", help="Distance between antennas.")
    parser.add_argument("-p1", nargs="+", required=True, help="List of antenna powers for craft 1.")
    parser.add_argument("-p2", nargs="+", required=True, help="List of antenna powers for craft 2.")
    
    args = parser.parse_args()

    dist = parse_unit(args.dist)
    p1 = [parse_unit(arg) for arg in args.p1]
    p2 = [parse_unit(arg) for arg in args.p2]
    
    result = strength(
        dist,
        communication_range(
            combined_power(*p1),
            combined_power(*p2)
        )
    )
    
    print(f"{round(result * 100)}%")


def strength(dist, _range):
    """Signal strength between two antennas."""
    x = 1.0 - min(dist/_range, 1.0)
    return -2*x**3 + 3*x**2


def combinability(*powers):
    """Calculate the combined antenna efficiency.

    Each antenna contributes based on its power and a combinability factor:
    - Default combinability: 0.75
    - Comm 16 (500 kW) antennas: 1.0

    Returns the weighted average combinability across all provided antennas.
    """
    c = lambda power: (1.0 if power == 500_000 else 0.75)
    return sum(p*c(p) for p in powers) / sum(powers)


def combined_power(*powers):
    """Calculate the antenna power for a single craft."""
    c = combinability(*powers)
    ps = max(powers)
    return ps*(sum(powers)/ps)**c


def communication_range(p1, p2):
    """Calculate the effective communication range between two antennas."""
    return sqrt(p1*p2)


def parse_unit(text:str):
    """Convert shorthand values like '5k', '12m', '3g' into integers."""
    multipliers = {"k": 1e3, "m": 1e6, "g": 1e9}
    
    unit = text[-1].lower()
    if unit in multipliers:        
        return int(float(text[:-1]) * multipliers[unit])
    else:
        return int(text)

    
if __name__ == "__main__":
    main()