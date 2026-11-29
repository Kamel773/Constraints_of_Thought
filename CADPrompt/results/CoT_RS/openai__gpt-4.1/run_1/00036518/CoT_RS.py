import cadquery as cq
import math

# Parameters
diam = 0.375  # Cylinder diameter
height = 0.691189  # Cylinder height
cut_len = 0.208765  # Length across top for the cutting plane
radius = diam / 2

# 1. Create the base cylinder
cyl = cq.Workplane('XY').circle(radius).extrude(height)

# 2. Define the cutting plane as a large wedge-shaped block to use for splitting
# We'll design the block so it slices off about 1/3 of the cylinder by creating a trapezoidal prism
# The cutting face starts at x = -radius (base), goes to x = -radius + cut_len (top), and closes at x = +radius (base)

# Points for the trapezoid (in the YZ plane, extruded along Y)
# We'll create the block wider than the cylinder so it fully cuts
block_width = diam * 2

# Trapezoid points (in XZ, to be extruded along Y)
# p1: base left (-radius, -block_width/2, 0)
# p2: base right (radius, -block_width/2, 0)
# p3: top right (radius, -block_width/2, height)
# p4: (-radius + cut_len, -block_width/2, height)
# p5: (-radius, -block_width/2, 0) [close]

points = [
    (-radius, 0),         # base left
    (radius, 0),          # base right
    (radius, height),     # top right
    (-radius + cut_len, height),  # top angled left
]

# Make the cutting solid
cut_solid = (
    cq.Workplane('XZ')
    .polyline(points)
    .close()
    .extrude(block_width)
    .translate((0, -block_width/2, 0))
)

# 3. Subtract the wedge from the cylinder to slice it
sliced = cyl.cut(cut_solid)

# 4. (Optional) rotate or reposition as needed for 'proper orientation' (here: leave as is, or adjust if needed)

# 5. Export the result
sliced.val().exportStl("CoT_RS.stl")