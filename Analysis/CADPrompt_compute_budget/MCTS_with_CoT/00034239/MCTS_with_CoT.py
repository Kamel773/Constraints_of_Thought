import cadquery as cq

# Dimensions
length = 1.5
width = 1.2
height = 0.15
center_hole_diam = 0.675
small_hole_diam = 0.1968
edge_offset = 0.033

# Create rectangular prism
result = cq.Workplane("XY").box(length, width, height)

# Central hole
result = result.faces("+Z").workplane().hole(center_hole_diam)

# Positions for small holes (on left and right side of central hole, spaced from edges)
hole_y = 0  # Centered in Y
x_left = -length/2 + edge_offset + small_hole_diam/2
x_right = length/2 - edge_offset - small_hole_diam/2

result = result.faces("+Z").workplane()
result = result.pushPoints([(x_left, hole_y), (x_right, hole_y)]).hole(small_hole_diam)

result.val().exportStl("MCTS_with_CoT.stl")