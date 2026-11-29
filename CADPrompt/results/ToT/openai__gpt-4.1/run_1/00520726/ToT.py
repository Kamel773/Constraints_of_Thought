import cadquery as cq

# Dimensions
rect_length = 0.5
rect_width = 0.5
rect_height = 0.633333

cyl_diameter = 0.316667
cyl_radius = cyl_diameter / 2
cyl_height = 0.116667

cavity_length = 0.411666
cavity_width = 0.411666
cavity_depth = 0.533333
cavity_recess = 0.05  # Distance from bottom to bottom of cavity

# Step 1: Create the rectangular block
block = cq.Workplane("XY").box(rect_length, rect_width, rect_height)

# Step 2: Add the cylinder on top, centered
cyl = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=rect_height / 2)
    .circle(cyl_radius)
    .extrude(cyl_height)
)
model = block.union(cyl)

# Step 3: Hollow out the bottom cavity
# The cavity top is at (bottom + cavity_depth + recess)
# Create cavity shape
cavity = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=-(rect_height/2) + (cavity_depth/2) + cavity_recess)
    .box(cavity_length, cavity_width, cavity_depth)
)
model = model.cut(cavity)

# Step 4: Translate so base of rectangle is at Z=0 (ground plane)
# After all operations, the base is at -rect_height/2, so move up by rect_height/2
model = model.translate((0, 0, rect_height/2))

# Step 5: Export
model.val().exportStl("ToT.stl")