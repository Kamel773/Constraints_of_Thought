import cadquery as cq

# Block dimensions
block_length = 0.5
block_width = 0.5
block_height = 0.633333

# Cylinder dimensions
cyl_diameter = 0.316667
cyl_radius = cyl_diameter / 2
cyl_height = 0.116667

# Cavity dimensions
cavity_length = 0.411666
cavity_width = 0.411666
cavity_depth = 0.533333
cavity_recess = 0.05  # Distance from block bottom to cavity bottom

# 1. Create the main block
model = cq.Workplane("XY").box(block_length, block_width, block_height)

# 2. Add the cylinder on top, centered
model = model.faces("+Z").workplane()
model = model.center(0, 0).circle(cyl_radius).extrude(cyl_height)

# 3. Create the bottom cavity, centered and recessed
cavity_z_offset = -block_height / 2 + cavity_depth / 2 + cavity_recess
cavity = (
    cq.Workplane("XY")
    .box(cavity_length, cavity_width, cavity_depth)
    .translate((0, 0, cavity_z_offset))
)
model = model.cut(cavity)

# 4. Translate the model so the base of the rectangle aligns with Z=0
down_shift = block_height / 2  # Move down so bottom is at Z=0
model = model.translate((0, 0, down_shift))

# 5. Export as STL
model.val().exportStl("CoT.stl")
