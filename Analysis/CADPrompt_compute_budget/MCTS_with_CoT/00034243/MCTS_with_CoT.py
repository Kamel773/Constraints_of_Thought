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
# Calculate offset for holes
offset = (main_radius) - (hole_radius) - padding
# Square layout, four positions
positions = [
    ( offset,  offset),
    ( offset, -offset),
    (-offset,  offset),
    (-offset, -offset)
]
# Create main cylinder
result = cq.Workplane("XY").circle(main_radius).extrude(main_height)
# Cut holes at calculated positions
for (x, y) in positions:
    result = result.faces("<Z").workplane(centerOption="CenterOfMass").pushPoints([(x, y)]).hole(hole_diameter, main_height + 0.2)
# Rotate 45 degrees around Z to align the holes diagonally
result = result.rotate((0, 0, 0), (0, 0, 1), 45)
# Rotate 90 degrees around Y axis
result = result.rotate((0, 0, 0), (0, 1, 0), 90)
# Center the part at the origin (move so that its center is at (0,0,0))
result = result.translate((0, 0, -main_height/2))
# Export to STL
result.val().exportStl("MCTS_with_CoT.stl")