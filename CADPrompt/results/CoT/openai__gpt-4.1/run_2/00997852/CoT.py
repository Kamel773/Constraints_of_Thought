import cadquery as cq

# Step 1: Create the base rectangle
base_length = 1.5
base_width = 0.153061
base_height = 0.918367

base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Step 2: Create the top, smaller rectangle
# Top rectangle dimensions
small_length = 1.43878
small_width = base_width  # Same width as the base
small_height = 0.841837
extrude_height = 0.229592

# Center the smaller rectangle on top of the base
# Calculate the offset in Z so the smaller rectangle sits on top
z_offset = base_height / 2  # Top surface of the base

tiered = (
    base
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(small_length, small_width)
    .extrude(extrude_height)
)

tiered.val().exportStl("CoT.stl")