# Signal Strength
Compute the communication signal strength between two objects based on their antenna configurations.

## Parameters
All parameters support shorthand units (e.g., `500k`, `12M`, `2G`).
- distance (m) — The separation between the two objects.
- p1 (W) — List of antenna powers for the first object.
- p2 (W) — List of antenna powers for the second object.


## Usage
```
python signal-strength.py <distance> -p1 <power1> <power2> ... -p2 <power1> <power2> ...
```
Note: A `500kW` antenna is treated as a Comm 16 with a combinability of 100%.

## Example
```
python signal-strength.py 11.65M -p1 2G -p2 500k 500k
> 83%
```