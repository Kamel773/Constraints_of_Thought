import cadquery as cq

# Dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

# Step 1: Create the base rectangular prism
base = (
    cq.Workplane('XY')
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Step 2: Position the upper rectangle on top of the base at one end
# For 'one end', align the upper block so its length matches the base, and its width is flush with one side (e.g., negative Y edge)
upper_offset_x = 0  # aligned in X (length direction)
upper_offset_y = -(base_width/2) + (upper_width/2)  # aligned to one end in Y
upper = (
    cq.Workplane('XY')
    .workplane(offset=base_height)  # move to top of base
    .transformed(offset=(upper_offset_x, upper_offset_y, 0))
    .rect(upper_length, upper_width)
    .extrude(upper_height)
)

# Step 3: Combine base and upper block
model = base.union(upper)

# Step 4: Create a circular hole through the center of the upper block, passing through both blocks
# Find the center of the upper block's top face
hole_center_x = 0  # same as model center in X
hole_center_y = upper_offset_y  # center in Y is offset by upper_offset_y
hole_depth = base_height + upper_height + 0.01  # a bit extra to ensure through hole
model = (
    model.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(hole_center_x, hole_center_y)
    .hole(hole_diameter, depth=hole_depth)
)

# Step 5: Center the model's geometric center at the origin
# Find the center of the bounding box and translate so it's at (0,0,0)
bb = model.val().BoundingBox()
center_x = (bb.xmin + bb.xmax) / 2
center_y = (bb.ymin + bb.ymax) / 2
center_z = (bb.zmin + bb.zmax) / 2
model = model.translate((-center_x, -center_y, -center_z))

# Export the model
model.val().exportStl("Const.stl")