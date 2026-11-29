import cadquery as cq

# Dimensions
length = 0.475652
width_base = 0.049547
width_top = 0.198188
height = 0.317101

# Create the base rectangle and extrude
base = cq.Workplane("XY").rect(length, width_base).extrude(height)

# Create the upper, narrower rectangle and extrude on top of base
upper = (
    cq.Workplane("XY")
    .rect(length, width_top)
    .extrude(height)
    .translate((0, 0, height))
)

# Combine both tiers into a single solid
result = base.union(upper)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
