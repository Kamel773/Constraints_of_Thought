import cadquery as cq

# Parameters
length = 1.125
width = 1.5
extrude_height = 0.039474
hole_diameter = 0.059211
inset_x = 0.108553
inset_y = 0.098684

# Create the main rectangular plate
plate = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(extrude_height)
)

# Calculate positions of the two holes (from the bottom-left origin)
hole1_center = (inset_x, width - inset_y)  # Top-left hole
hole2_center = (inset_x, inset_y)          # Bottom-left hole

# Add through holes
result = (
    plate
    .faces("+Z")
    .workplane()
    .pushPoints([hole1_center, hole2_center])
    .hole(hole_diameter)
)

# Export the result
result.val().exportStl("Const.stl")