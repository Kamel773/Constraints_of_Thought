import cadquery as cq

# Dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

# Create base block
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# The upper block is positioned so its back face is flush with the base's back face (i.e., at one end)
# Let's position the upper block so that its center is at the same X as the base, but its Y center is offset
# The base is centered at (0,0), so its Y runs from -0.375 to +0.375
# The upper block should sit at the 'top' (i.e., positive Y), so its Y center is at base_width/2 - upper_width/2
upper_block_offset_y = (base_width/2) - (upper_width/2)

upper = (
    base.faces(">Z")
    .workplane()
    .center(0, upper_block_offset_y)
    .rect(upper_length, upper_width)
    .extrude(upper_height)
)

# The overall height is base_height + upper_height

# Now, make the through hole: it should go through both blocks, centered on the upper block
hole_center_y = upper_block_offset_y
hole_center_z = (base_height + upper_height) / 2  # But hole will go all the way through

model_with_hole = (
    upper.faces(">Z")
    .workplane(origin=(0, hole_center_y, base_height+upper_height))
    .hole(hole_diameter, base_height + upper_height)
)

# Now, center the model's geometric center at the origin
# Find the bounding box center and translate
bb = model_with_hole.val().BoundingBox()
dx = -(bb.xmax + bb.xmin) / 2

dy = -(bb.ymax + bb.ymin) / 2
dz = -(bb.zmax + bb.zmin) / 2
final_model = model_with_hole.translate((dx, dy, dz))

# Export as STL
final_model.val().exportStl("ToT.stl")