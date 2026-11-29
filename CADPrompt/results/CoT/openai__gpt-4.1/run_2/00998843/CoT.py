import cadquery as cq

# Step 1: Create the base rectangle (0.5 x 0.75 x 0.15)
base_length = 0.5
base_width = 0.75
base_height = 0.15

top_width = 0.35
top_height = 0.15
hole_diameter = 0.2

delta_width = (base_width - top_width) / 2

# Start by creating the base at (0,0,0), centered on the XY plane
result = cq.Workplane('XY').box(base_length, base_width, base_height)

# Step 2: Create the upper tier (same length, reduced width), positioned at one end
# The upper block should be on top, and shifted so its back face aligns with the base's back face (in -Y direction)
top_center_y = - (base_width / 2) + (top_width / 2)
top_center_z = base_height / 2 + top_height / 2

result = result.union(
    cq.Workplane('XY')
    .workplane(offset=top_center_z) # move up to top of base
    .center(0, top_center_y)        # shift to align at one end
    .box(base_length, top_width, top_height)
)

# Step 3: Cut a hole through the center of the upper tier, passing through both blocks
# The center of the upper block is at (0, top_center_y, base_height + top_height/2)
hole_height = base_height + top_height + 0.1 # make sure it fully passes through
result = result.faces('>Z').workplane(centerOption="CenterOfMass").center(0, top_center_y).hole(hole_diameter, hole_height)

# Step 4: Move the model so that its geometric center is at the origin
center = result.val().Center()
result = result.translate((-center.x, -center.y, -center.z))

# Export as STL
result.val().exportStl("CoT.stl")
