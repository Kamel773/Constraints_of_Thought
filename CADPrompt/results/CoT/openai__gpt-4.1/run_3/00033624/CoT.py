import cadquery as cq

# Parameters
overall_length = 0.21429
width = 0.75
height = 0.21429
hole_diameter = 0.05371
edge_padding = 0.048699

# Create the base rectangle and extrude it
result = (
    cq.Workplane("XY")
    .rect(overall_length, width)
    .extrude(height)
)

# Calculate Y positions for both holes (centered in width)
hole_y = 0  # centered along Y

# Calculate X positions for holes (near each end, offset by edge_padding)
hole_x1 = -overall_length/2 + edge_padding
hole_x2 =  overall_length/2 - edge_padding

# Place holes through the part (all the way through height)
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(hole_x1, hole_y), (hole_x2, hole_y)])
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("CoT.stl")