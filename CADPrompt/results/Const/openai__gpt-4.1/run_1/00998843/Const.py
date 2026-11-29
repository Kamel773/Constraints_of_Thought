import cadquery as cq

# Parameters
length = 0.5
width = 0.75
extrusion_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_extrusion_height = 0.15
hole_diameter = 0.2

# Step 1 & 2: Base rectangle and extrusion
base = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(extrusion_height)
)

# Step 3: Upper rectangle sketch
# Position: aligned at one end in Y (along width), centered in X (length)
# The base's bottom face is at Z=0, top face at Z=extrusion_height
# Place upper rectangle so its lower face sits on base's top face,
# centered in X, and its Y-min coincides with the base's Y-min
# Y-min of base = -width/2
# Y-min of upper = -upper_width/2 + offset_y
# Set offset_y so that upper's Y-min == base's Y-min =>
#   -upper_width/2 + offset_y = -width/2  => offset_y = (upper_width - width)/2
upper_offset_y = (upper_width - width) / 2  # This is negative
upper_block = (
    base.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, upper_offset_y)
    .rect(upper_length, upper_width, centered=True)
    .extrude(upper_extrusion_height)
)

# Step 5: Create a vertical hole through both blocks, centered on upper tier
# The hole should go through the full height (extrusion_height + upper_extrusion_height)
# The center is at (0, upper_offset_y, extrusion_height + upper_extrusion_height/2)
# We'll drill from above the upper block, all the way through
hole_depth = extrusion_height + upper_extrusion_height + 1e-3  # extra to ensure through all
model_with_hole = (
    upper_block.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, upper_offset_y)
    .hole(hole_diameter, depth=hole_depth)
)

# Step 6: Translate so that the center of mass is at the origin
# Get current center of mass
com = model_with_hole.val().Center()
# Translate by negative center of mass
final_model = model_with_hole.translate((-com.x, -com.y, -com.z))

# Export as STL
final_model.val().exportStl("Const.stl")