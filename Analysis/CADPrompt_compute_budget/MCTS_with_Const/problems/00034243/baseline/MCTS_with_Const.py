import cadquery as cq
import math

main_dia = 1.5
main_radius = main_dia / 2
main_height = 0.1
hole_dia = 0.1124
hole_radius = hole_dia / 2
padding = 0.041187

# Calculate offset from center to each hole (square layout)
hole_offset = main_radius - hole_radius - padding
# Square layout: 4 holes at (+x,+y), (+x,-y), (-x,+y), (-x,-y)
positions = [
    ( hole_offset,  hole_offset),
    ( hole_offset, -hole_offset),
    (-hole_offset,  hole_offset),
    (-hole_offset, -hole_offset)
]

# Create the main cylinder at the origin
result = cq.Workplane("XY").circle(main_radius).extrude(main_height)

# Cut four cylindrical holes through the main cylinder
for (x, y) in positions:
    result = result.faces("<Z").workplane(centerOption="CenterOfMass").pushPoints([(x, y)]).hole(hole_dia, main_height)

# Rotate the entire configuration by 45 deg about Z to align hole square diagonally
result = result.rotate((0, 0, 0), (0, 0, 1), 45)

# Rotate 90 deg about Y axis
result = result.rotate((0, 0, 0), (0, 1, 0), 90)

# Translate to center the object in 3D space (since extrusion is along X now)
# After rotation, the cylinder's axis is along X, so center it at origin
# Move by -main_height/2 along X so that the center of the cylinder is at the origin
result = result.translate((-main_height/2, 0, 0))

result.val().exportStl("MCTS_with_Const.stl")