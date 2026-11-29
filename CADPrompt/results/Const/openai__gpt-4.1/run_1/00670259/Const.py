import cadquery as cq

# Step 1: Define outer rectangle profile dimensions (meters)
outer_width = 0.06
outer_length = 0.06

# Step 2: Calculate inner rectangle profile with uniform padding
padding = 0.0045
inner_width = outer_width - 2 * padding
inner_length = outer_length - 2 * padding

# Step 3: Create hollow rectangular cross-section (pipe profile)
# Start a 2D workplane and use wire difference to make a hollow rectangle
pipe_profile = (
    cq.Workplane("XY")
    .rect(outer_width, outer_length)
    .rect(inner_width, inner_length)
    .wire()
    .toPending()
    .extrude(0.75)
)

# Step 4: Assign the extruded solid to pipe
pipe = pipe_profile

# Export as STL
pipe.val().exportStl("Const.stl")