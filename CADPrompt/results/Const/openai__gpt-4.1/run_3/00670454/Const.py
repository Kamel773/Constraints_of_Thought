import cadquery as cq

# Parameters
length = 1.125
width = 1.5
height = 0.039474
hole_diameter = 0.059211
inset_x = 0.108553  # Inset from left edge (length direction)
inset_y = 0.098684  # Inset from top/bottom edge (width direction)

# Calculate hole centers
hole1_center = (inset_x, inset_y)
hole2_center = (inset_x, width - inset_y)

# Step 1: Create rectangle sketch (base face is in XY plane, lower left at (0,0))
plate = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2-5: Add two through-holes by subtracting cylinders at specified positions
result = (
    plate
    .faces("<Z")  # Select bottom face (XY plane at z=0)
    .workplane()
    .pushPoints([hole1_center, hole2_center])
    .hole(hole_diameter)
)

# Export the final solid as STL
result.val().exportStl("Const.stl")