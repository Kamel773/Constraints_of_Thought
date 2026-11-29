import cadquery as cq

# Rectangle parameters
length = 0.21429
width = 0.75
height = 0.21429

# Hole parameters
diameter = 0.05371
radius = diameter / 2
padding = 0.048699

# Calculate hole positions (along the long length, centered in width)
hole_y = 0  # centered in width
half_length = length / 2
hole1_x = -half_length + padding
hole2_x = half_length - padding

# Create the base rectangular solid
result = (
    cq.Workplane("XY")
    .box(length, width, height)
    # Create holes on the top face, through the object
    .faces(">Z").workplane(centerOption="CenterOfMass")
    .pushPoints([(hole1_x, hole_y), (hole2_x, hole_y)])
    .hole(diameter, height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
