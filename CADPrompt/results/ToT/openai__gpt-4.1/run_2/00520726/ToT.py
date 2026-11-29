import cadquery as cq

# Dimensions
rect_length = 0.5
rect_width = 0.5
rect_height = 0.633333
cyl_diameter = 0.316667
cyl_height = 0.116667
cavity_length = 0.411666
cavity_width = 0.411666
cavity_depth = 0.533333
cavity_recess = 0.05  # Cavity bottom is recessed this much from bottom surface

# Create the main rectangular block (centered at (0,0,0), by default bottom at z=0)
block = cq.Workplane("XY").box(rect_length, rect_width, rect_height, centered=(True, True, False))

# Add cylinder on top, centered on the top face of the block
cyl = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=rect_height)
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

model = block.union(cyl)

# Hollow out the cavity from the bottom
cavity = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=cavity_recess)
    .box(cavity_length, cavity_width, cavity_depth, centered=(True, True, False))
)

model = model.cut(cavity)

# Translate the model so that the base of the rectangle aligns with the ground plane
min_z = model.val().BoundingBox().zmin
if min_z != 0:
    model = model.translate((0, 0, -min_z))

# Export as STL
model.val().exportStl("ToT.stl")