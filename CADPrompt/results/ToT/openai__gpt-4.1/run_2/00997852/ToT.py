import cadquery as cq

# Base parameters
base_length = 1.5
base_width = 0.153061
base_height = 0.918367

# Top tier parameters
upper_length = 1.43878
upper_width = 0.841837
upper_height = 0.229592

# Create the base
result = cq.Workplane("XY").box(base_length, base_width, base_height)

# Add the upper tier, centered on top of the base
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(upper_length, upper_width)
    .extrude(upper_height)
)

# Export to STL
result.val().exportStl("ToT.stl")