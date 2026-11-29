import cadquery as cq
import math
main_diam = 1.5
main_radius = main_diam / 2.0
main_height = 0.1
hole_diam = 0.1124
hole_radius = hole_diam / 2.0
padding = 0.041187
# Distance from center to hole center
hole_offset = (main_radius - hole_radius - padding)
hole_positions = [
    ( hole_offset,  hole_offset),
    (-hole_offset,  hole_offset),
    (-hole_offset, -hole_offset),
    ( hole_offset, -hole_offset)
]
# Create main cylinder
result = cq.Workplane("XY").circle(main_radius).extrude(main_height)
# Cut holes
for x, y in hole_positions:
    result = result.faces("<Z").workplane().pushPoints([(x, y)]).hole(hole_diam, main_height)
# Rotate square of holes by 45 deg (about Z)
result = result.rotate((0, 0, 0), (0, 0, 1), 45)
# Rotate part 90 deg about Y
result = result.rotate((0, 0, 0), (0, 1, 0), 90)
# Center the model in 3D space (shift so center at (0,0,0))
# After rotation, the cylinder's Z is now X, so shift -main_height/2 along new Z (old X)
# We want the center at (0,0,0), so translate along X by -main_height/2
result = result.translate((-main_height/2, 0, 0))
result.val().exportStl("MCTS_with_Const.stl")