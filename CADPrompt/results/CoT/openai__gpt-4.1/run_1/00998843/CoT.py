import cadquery as cq

# Dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

# Create the base block
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# The upper block is positioned so its bottom face is on top of the base,
# and it is aligned at one end along the width (Y axis).
# Calculate the Y shift: (base_width/2 - upper_width/2)
upper_y_shift = (base_width/2 - upper_width/2)

upper = (
    base.faces(">Z")  # select top face of the base
    .workplane(centerOption="CenterOfMass")
    .center(0, -upper_y_shift)
    .rect(upper_length, upper_width)
    .extrude(upper_height)
)

# Combine the two solids
model = upper

# The hole is through the upper block center, which is at 
# X = 0 (centered in length), Y = -upper_y_shift (centered in upper block in width),
# and passes through both blocks
hole_depth = base_height + upper_height
model = (
    model.faces(">Z")
    .workplane(origin=(0, -upper_y_shift, base_height + upper_height))
    .hole(hole_diameter, hole_depth)
)

# Now, find the center of the combined model's bounding box
bb = model.val().BoundingBox()
center_x = (bb.xmax + bb.xmin) / 2
center_y = (bb.ymax + bb.ymin) / 2
center_z = (bb.zmax + bb.zmin) / 2

# Move the model so its geometric center is at the origin
model = model.translate((-center_x, -center_y, -center_z))

# Export as STL
model.val().exportStl("CoT.stl")
