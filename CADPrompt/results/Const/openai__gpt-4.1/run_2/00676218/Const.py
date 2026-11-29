import cadquery as cq

# Parameters
base_side = 1.5
extrude_height = 0.023438
margin = 0.05625
small_side = base_side - 2 * margin

# Step 1: Create base square
base = (
    cq.Workplane("XY")
    .rect(base_side, base_side)
    .extrude(extrude_height)
)

# Step 2: Create smaller square on top of base
smaller_square = (
    cq.Workplane("XY")
    .workplane(offset=extrude_height)
    .rect(small_side, small_side)
    .extrude(extrude_height)
)

# Step 3: Combine both solids
result = base.union(smaller_square)

# Export as STL
result.val().exportStl("Const.stl")