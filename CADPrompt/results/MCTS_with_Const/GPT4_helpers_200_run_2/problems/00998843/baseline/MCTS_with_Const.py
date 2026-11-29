import cadquery as cq

# Define dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

# Calculate offsets for alignment
# The upper block is aligned at one end (let's use the -Y end)
# Its center along Y is shifted from base center by -(base_width/2 - upper_width/2)
x_offset = 0
y_offset = -(base_width/2 - upper_width/2)
z_offset = base_height/2 + upper_height/2

# Start with the base
result = cq.Workplane("XY").box(base_length, base_width, base_height)

# Add upper block on top at one end
result = result.faces(">Z").workplane().transformed(offset=(0, y_offset, 0)).box(base_length, upper_width, upper_height)

# The center of the upper block in model coordinates:
hole_center_y = y_offset
hole_center_z = base_height + upper_height/2
# Drill hole through both blocks from the top
result = result.faces(">Z").workplane(centerOption="CenterOfMass").hole(hole_diameter, base_height + upper_height)

# Now, compute model's geometric center and shift to origin
# Bounding box min/max
bb = result.val().BoundingBox()
center_x = (bb.xmax + bb.xmin)/2
center_y = (bb.ymax + bb.ymin)/2
center_z = (bb.zmax + bb.zmin)/2
result = result.translate((-center_x, -center_y, -center_z))

result.val().exportStl("MCTS_with_Const.stl")