import cadquery as cq
# Step 1: Create the base cylinder
base_diameter = 0.15
base_radius = base_diameter / 2
base_height = 0.0375
result = cq.Workplane("XY").circle(base_radius).extrude(base_height)
# Step 2: Add the rectangular stem
stem_length = 0.691425
stem_width = 0.093715
stem_height = 0.02625
# Position: On top of cylinder, short edge tangent to cylinder's top
# The stem's width matches the cylinder's diameter for tangency
# So align the stem so its -Y edge is tangent to the cylinder's +Y edge, and center in X
# The stem is positioned with its bottom at Z = base_height
stem_center_y = base_radius + (stem_width / 2)
result = result.union(
    cq.Workplane("XY")
    .center(0, stem_center_y)
    .workplane(offset=base_height)
    .rect(stem_length, stem_width)
    .extrude(stem_height)
)
# Step 3: Rotate for proper thermometer orientation (rotate -90 deg around X so stem points up Z)
result = result.rotate((0,0,0), (1,0,0), -90)
result.val().exportStl("MCTS_with_Const.stl")