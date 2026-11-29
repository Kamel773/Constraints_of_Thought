import cadquery as cq
# Create the cylinder with diameter 1.31858 and height 0.468766
cyl = cq.Workplane("XY").circle(1.31858 / 2).extrude(0.468766)
# Create the rectangular prism (box) with length 1.5, width 0.1875, height 0.075
# Centered on the origin
box = cq.Workplane("XY").box(1.5, 0.1875, 0.075)
# Move the box so its bottom face sits on top of the cylinder, centered
box_on_cyl = box.translate((0, 0, 0.468766 / 2 + 0.075 / 2))
# Combine cylinder and box
result = cyl.union(box_on_cyl)
result.val().exportStl("MCTS_with_Const.stl")