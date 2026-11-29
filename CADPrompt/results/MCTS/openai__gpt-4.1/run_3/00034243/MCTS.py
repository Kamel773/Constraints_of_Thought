import cadquery as cq
import math

# Main cylinder dimensions
main_diameter = 1.5
main_radius = main_diameter / 2
main_height = 0.1

# Hole parameters
hole_diameter = 0.1124
hole_radius = hole_diameter / 2
hole_padding = 0.041187

# Calculate offset from center to each hole (along X and Y before rotation)
hole_offset = (main_radius - hole_radius - hole_padding)

# Positions for the four holes in a square layout (before rotation)
hole_positions = [
    ( hole_offset,  hole_offset),
    (-hole_offset,  hole_offset),
    (-hole_offset, -hole_offset),
    ( hole_offset, -hole_offset)
]

# 1. Create main cylinder
result = (
    cq.Workplane("XY")
    .circle(main_radius)
    .extrude(main_height)
)

# 2. Create the four holes (sketch circles and cut through)
for x, y in hole_positions:
    result = (
        result.faces("<Z")
        .workplane(centerOption="CenterOfMass")
        .pushPoints([(x, y)])
        .hole(hole_diameter, depth=main_height + 1e-3)  # Make sure it cuts through
    )

# 3. Rotate the entire configuration by 45 degrees around Z-axis
def rotate_about_center(obj, angle_deg, axis_tuple):
    # Rotate the part about its own center
    center = obj.val().BoundingBox().center
    return obj.rotateAboutCenter(axis_tuple, angle_deg)

# CadQuery's rotateAboutCenter rotates about the part's bounding box center
result = result.rotateAboutCenter((0,0,1), 45)

# 4. Rotate the part 90 degrees around Y-axis
result = result.rotateAboutCenter((0,1,0), 90)

# 5. Center the part in 3D space (optional: translate so base is at Z=0)
# After the rotations, the part's bounding box may not start at Z=0, so translate accordingly
bbox = result.val().BoundingBox()
min_z = bbox.zmin
result = result.translate((0,0,-min_z))

# Export as STL
result.val().exportStl("MCTS.stl")