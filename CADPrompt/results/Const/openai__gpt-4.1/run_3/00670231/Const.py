import cadquery as cq

# Step 1: Define rectangle parameters
length = 0.9  # along X
width = 1.5   # along Y
extrude_height = 0.75
hole_diameter = 0.45
hole_offset = 0.075  # offset to the left (negative X)

# Step 1: Create the base rectangle on the XY plane
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(extrude_height)
)

# Step 3 & 4: Compute hole center (offset from rectangle center)
hole_center_x = -hole_offset  # since center is at (0,0), just offset X
hole_center_y = 0.0

# Step 5: Add through hole at the specified position
result = (
    base
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .center(hole_center_x, hole_center_y)
    .hole(hole_diameter, depth=extrude_height)
)

# Export the result
result.val().exportStl("Const.stl")