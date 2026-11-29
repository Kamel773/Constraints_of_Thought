import cadquery as cq
import math

# Main cylinder parameters
main_diameter = 1.5
main_radius = main_diameter / 2
main_height = 0.1

# Hole parameters
hole_diameter = 0.1124
hole_radius = hole_diameter / 2
padding = 0.041187

# Calculate offset for hole centers
hole_offset = (main_radius - hole_radius - padding)

# Coordinates for square pattern (before 45deg rotation)
hole_coords = [
    ( hole_offset,  hole_offset),
    (-hole_offset,  hole_offset),
    (-hole_offset, -hole_offset),
    ( hole_offset, -hole_offset)
]

# Create main cylinder
result = (
    cq.Workplane("XY")
    .circle(main_radius)
    .extrude(main_height)
)

# Cut holes (first, before rotation)
for (x, y) in hole_coords:
    result = (
        result.faces("<Z")
        .workplane(centerOption="CenterOfMass")
        .center(x, y)
        .hole(hole_diameter, depth=main_height + 0.01)  # Slightly deeper to ensure proper cut
    )

# Rotate the holes' square layout by 45 degrees around cylinder axis (Z)
result = result.rotate((0,0,0), (0,0,1), 45)

# Rotate the whole part 90 deg around Y-axis
result = result.rotate((0,0,0), (0,1,0), 90)

# Center the part in 3D space: After Y-rotation, the cylinder axis is along X, so recenter on (0,0,0)
# The main cylinder is from x=0 to x=main_height, so shift by -main_height/2 in X to center
result = result.translate((-main_height/2, 0, 0))

# Export to STL
result.val().exportStl("MCTS.stl")