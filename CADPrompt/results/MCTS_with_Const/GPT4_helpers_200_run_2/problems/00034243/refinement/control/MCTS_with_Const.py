import cadquery as cq
import math
# Main cylinder parameters
d_main = 1.5
r_main = d_main / 2
h_main = 0.1
# Hole parameters
d_hole = 0.1124
r_hole = d_hole / 2
padding = 0.041187
# Calculate offset for hole centers
offset = (r_main) - (r_hole) - padding
# Positions for holes in a square layout (before rotation)
hole_positions = [
    ( offset,  offset),
    (-offset,  offset),
    (-offset, -offset),
    ( offset, -offset)
]
# Create main cylinder
result = cq.Workplane("XY").circle(r_main).extrude(h_main)
# Cut four holes
for x, y in hole_positions:
    result = result.faces("<Z").workplane(centerOption="CenterOfMass").moveTo(x, y).hole(d_hole, h_main)
# Rotate the entire part 45 deg about Z to align holes diagonally
result = result.rotate((0,0,0), (0,0,1), 45)
# Rotate 90 deg about Y axis
result = result.rotate((0,0,0), (0,1,0), 90)
# Center the part at the origin (move so center of bounding box is at (0,0,0))
bb = result.val().BoundingBox()
center_x = (bb.xmax + bb.xmin)/2
center_y = (bb.ymax + bb.ymin)/2
center_z = (bb.zmax + bb.zmin)/2
result = result.translate((-center_x, -center_y, -center_z))
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
