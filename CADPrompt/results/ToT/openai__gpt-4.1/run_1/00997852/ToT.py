import cadquery as cq

# Base rectangle
base_length = 1.5
base_width = 0.153061
base_height = 0.918367

# Top tier rectangle
upper_length = 1.43878
upper_width = 0.841837  # This is height in the sketch, but for CQ it's the width in the XY plane
upper_height = 0.229592

# Create the base
result = (
    cq.Workplane('XY')
    .box(base_length, base_width, base_height)
)

# Add the upper tier, centered on top
result = (
    result
    .faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .rect(upper_length, upper_width, forConstruction=False)
    .extrude(upper_height)
)

result.val().exportStl("ToT.stl")