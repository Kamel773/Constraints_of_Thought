import cadquery as cq

# Base rectangle dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15

# Upper rectangle dimensions
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15

# Hole
hole_diameter = 0.2

# Create base block
base = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)

# The upper rectangle is positioned at one end along the width (Y axis). To get it at one end, offset by (base_width/2 - upper_width/2) along Y.
offset_y = (base_width/2) - (upper_width/2)

# Build the upper block on top of the base, at one end
upper = base.faces('>Z').workplane(centerOption='CenterOfMass').center(0, -offset_y).rect(upper_length, upper_width).extrude(upper_height)

# The center of the upper block relative to the base is at Y = (base_width/2 - upper_width/2) - (base_width/2) + (upper_width/2) = -(base_width - upper_width)/2
# Since the upper block sits on top of the base, its center Z is at base_height + upper_height/2
# The overall bounding box center is halfway along Z and Y. Since the footprint is symmetric in X, only Y and Z are offset.
total_height = base_height + upper_height

# Compute center of geometry for translation
# The center in Y is: (0) (base) * (base_height/2) + (-(base_width - upper_width)/2) * upper_height / total_height
# But to center the object, shift by (upper_width - base_width)/2 * (upper_height / total_height)
# However, for a simple two-block object, the geometric center in Z is at (base_height * (base_height/2) + upper_height * (base_height + upper_height/2)) / total_height

# Let's get the bounding box after making the union, and shift accordingly
solid = upper

# Cut the hole: The hole passes through both blocks, and is centered in the upper block
hole_y = -offset_y
hole_z1 = 0
hole_z2 = total_height
solid = solid.faces('>Z').workplane(centerOption='CenterOfMass').center(0, hole_y).hole(hole_diameter, total_height + 1e-3)

# Compute bounding box center and shift to origin
bbox = solid.val().BoundingBox()
center_x = (bbox.xmin + bbox.xmax)/2
center_y = (bbox.ymin + bbox.ymax)/2
center_z = (bbox.zmin + bbox.zmax)/2
solid = solid.translate((-center_x, -center_y, -center_z))

solid.val().exportStl("MCTS_with_CoT.stl")