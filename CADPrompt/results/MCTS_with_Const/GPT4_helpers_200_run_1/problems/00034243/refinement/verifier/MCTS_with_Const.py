import cadquery as cq
import math

# Parameters
main_diameter = 1.5
main_radius = main_diameter / 2.0
main_height = 0.1
hole_diameter = 0.1124
hole_radius = hole_diameter / 2.0
padding = 0.041187

# Calculate offset for hole centers
offset = main_radius - hole_radius - padding

# Positions for holes before rotation
positions = [
    ( offset,  offset),
    ( offset, -offset),
    (-offset, -offset),
    (-offset,  offset)
]

# Create main cylinder with correct height
wp = cq.Workplane('XY').circle(main_radius).extrude(main_height)

# Place holes using pushPoints and cut through all
wp = wp.faces('>Z').workplane(centerOption='CenterOfMass')
wp = wp.pushPoints(positions).hole(hole_diameter, main_height)

# Rotate the square of holes 45 deg around Z, then rotate 90 deg around Y
wp = wp.rotate((0,0,0), (0,0,1), 45)
wp = wp.rotate((0,0,0), (0,1,0), 90)

# Center part in Z (so midplane is z=0)
wp = wp.translate((0,0,-main_height/2))

result = wp
result.val().exportStl("MCTS_with_Const.stl")
