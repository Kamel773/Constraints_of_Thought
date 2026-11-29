import cadquery as cq

# Step 1: Create the base rectangle (0.5 x 0.75 x 0.15)
base_length = 0.5
base_width = 0.75
base_height = 0.15

top_width = 0.35
top_height = 0.15
hole_diameter = 0.2

# Build base
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Step 2: Create upper rectangle (same length, reduced width) at one end
# The upper block is positioned so that its back edge aligns with the back edge of the base, at Z = base_height/2 + top_height/2
# Calculate offset in Y so that the upper block sits at one end of the base
# Let's choose the positive Y end
y_offset = (base_width - top_width)/2
# The Z position is on top of the base
z_offset = (base_height + top_height)/2

top_block = (
    cq.Workplane("XY")
    .transformed(offset=(0, y_offset, z_offset))
    .box(base_length, top_width, top_height)
)

# Step 3: Combine base and top block
model = base.union(top_block)

# Step 4: Cut circular hole through center of upper block, passes through the whole model
# The center of the upper block in X: 0, in Y: (base_width/2 - top_width/2), in Z: (base_height + top_height)/2
hole_center_y = y_offset
hole_center_z = z_offset

model = (
    model.faces('>Z')
    .workplane(centerOption="CenterOfBoundBox")
    .center(0, hole_center_y)
    .hole(hole_diameter, depth=base_height + top_height + 0.01)  # Extra 0.01 to ensure through
)

# Step 5: Center the model on the origin
# The model's bounding box extends from -base_length/2 to +base_length/2 in X,
# from -base_width/2 to +base_width/2 in Y, and from - (base_height + top_height)/2 to + (base_height + top_height)/2 in Z
# So its geometric center is already at (0,0,0)
# But since the top block is at one end, we should shift in Y so the geometric center is at Y=0
# Calculate centroid in Y:
# Base centroid Y: 0
# Top block centroid Y: y_offset
# Volumes:
base_vol = base_length * base_width * base_height
top_vol = base_length * top_width * top_height
total_vol = base_vol + top_vol
centroid_y = (0 * base_vol + y_offset * top_vol) / total_vol

# Shift entire model by -centroid_y in Y
displaced_model = model.translate((0, -centroid_y, 0))

displaced_model.val().exportStl("CoT_RS.stl")
