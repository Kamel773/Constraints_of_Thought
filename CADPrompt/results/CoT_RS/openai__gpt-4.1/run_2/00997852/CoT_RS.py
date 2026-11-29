import cadquery as cq

# Step 1: Create the base rectangle
base_length = 1.5
base_width = 0.153061
base_height = 0.918367

base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Step 2: Create the upper tier (smaller rectangle)
top_length = 1.43878
top_width = base_width  # Width remains same as base
# Place the smaller rectangle on top, centered
# The base top face is at z = base_height / 2
# We want to start the second extrusion from there
# So, move to the top face, then workplane()
top_height = 0.841837
extrude_height = 0.229592

tier = (
    base.faces(">Z")
        .workplane(centerOption="CenterOfBoundBox")
        .rect(top_length, top_height, centered=True)
        .extrude(extrude_height)
)

# Export the result
tier.val().exportStl("CoT_RS.stl")