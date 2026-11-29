import cadquery as cq
import math

# Dimensions
cylinder_diameter = 1.5
cylinder_height = 0.375
central_hole_diameter = 0.1875
small_hole_diameter = 0.1125
small_hole_offset = 0.24375  # radial distance from center
num_small_holes = 3

# Create base cylinder
result = (
    cq.Workplane("XY")
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
)

# Cut central hole
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .hole(central_hole_diameter)
)

# Calculate positions for small holes (triangular pattern)
angles_deg = [0, 120, 240]
small_hole_positions = [
    (
        small_hole_offset * math.cos(math.radians(a)),
        small_hole_offset * math.sin(math.radians(a))
    )
    for a in angles_deg
]

# Cut three smaller holes
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints(small_hole_positions)
    .hole(small_hole_diameter)
)

# Export as STL
result.val().exportStl("MCTS.stl")