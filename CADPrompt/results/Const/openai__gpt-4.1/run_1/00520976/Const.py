import cadquery as cq

# Step 1: Create the base square on the XY plane, centered at (0,0)
base_side = 0.75
base = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(base_side, base_side)
)

# Step 2: Extrude the base square along the Z-axis to a height of 0.25 units
base_height = 0.25
solid = base.extrude(base_height)

# Step 3: Sketch the smaller square at the top-right corner of the base, so their top-right corners coincide
small_side = base_side / 5  # 0.15
# The center of the base is at (0,0); its top-right corner is at (base_side/2, base_side/2)
# The small square's center must be offset so its top-right corner matches this point:
# center_x = (base_side/2) - (small_side/2)
# center_y = (base_side/2) - (small_side/2)
small_center_x = (base_side / 2) - (small_side / 2)
small_center_y = (base_side / 2) - (small_side / 2)

cut_sketch = (
    cq.Workplane("XY")
    .workplane(offset=base_height)
    .center(small_center_x, small_center_y)
    .rect(small_side, small_side)
)

# Step 4: Negatively extrude the smaller square downward by 0.5 units to cut material
cut_depth = 0.5
solid = solid.cut(
    cut_sketch.extrude(-cut_depth)
)

# Export the result
solid.val().exportStl("Const.stl")