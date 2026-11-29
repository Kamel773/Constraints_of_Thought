import cadquery as cq
# There is a real error: the box is being unioned with the cylinder at the wrong position (z offset is too large), and the union is not preserving the box's dimensions because of a union with coincident faces, potentially fusing them. Instead, we will use combine=False to preserve the box on top, or join the solids after placing them correctly.

# Cylinder parameters
cylinder_height = 0.468766
cylinder_diameter = 1.31858

# Box parameters
box_length = 1.5
box_width = 0.1875
box_height = 0.075

# Create the cylinder on the XY plane, base at z=0
cyl = cq.Workplane('XY').circle(cylinder_diameter / 2).extrude(cylinder_height)

# The box should sit horizontally (length along X, width along Y), centered above cylinder
# The base of the box should touch the top of the cylinder
box_bottom_z = cylinder_height

box = cq.Workplane('XY').box(box_length, box_width, box_height).translate((0, 0, box_bottom_z + box_height/2))

# Combine both solids
result = cyl.union(box)

result.val().exportStl("MCTS_with_Const.stl")
