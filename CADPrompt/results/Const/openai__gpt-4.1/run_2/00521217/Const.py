import cadquery as cq

# Parameters
main_diameter = 0.059646
main_height = 0.750036
small_diameter = main_diameter / 2  # 0.029823
small_height = main_height * 5     # 3.75018

# Step 1-2: Create main large cylinder
main_cyl = (
    cq.Workplane("XY")
    .circle(main_diameter / 2)
    .extrude(main_height)
)

# Step 3: Create smaller, longer cylinder for the bottom extension
small_cyl = (
    cq.Workplane("XY")
    .circle(small_diameter / 2)
    .extrude(small_height)
)

# Step 4: Position the small cylinder so its top face is coincident with the bottom of the main cylinder
# The small cylinder is translated down by its height, so its top face matches the bottom of the main cylinder
small_cyl = small_cyl.translate((0, 0, -small_height))

# Step 5: Union the two cylinders
result = main_cyl.union(small_cyl)

# Export
result.val().exportStl("Const.stl")