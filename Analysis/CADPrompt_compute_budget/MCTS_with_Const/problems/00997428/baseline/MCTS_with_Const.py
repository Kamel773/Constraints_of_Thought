import cadquery as cq

# Dimensions
outer_diam = 0.503822
height = 0.75
inner_diam = 0.426316
hollow_depth = 0.710526
rod_diam = 0.05921
rod_length = 0.631579
rod_margin_top = 0.049342

# 1. Create outer cylinder
result = cq.Workplane("XY").circle(outer_diam/2).extrude(height)

# 2. Hollow inside (do not cut through entire cylinder)
result = result.faces("<Z").workplane().circle(inner_diam/2).cutBlind(-hollow_depth)

# 3. Add the rod (handle)
rod_z = height - rod_margin_top - (rod_diam/2)
rod = (
    cq.Workplane("YZ")
    .center(0, rod_z)
    .circle(rod_diam/2)
    .extrude(rod_length, both=True)
)
result = result.union(rod)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")