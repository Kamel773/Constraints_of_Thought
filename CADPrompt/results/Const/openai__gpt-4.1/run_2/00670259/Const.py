import cadquery as cq

# Step 1: Define outer rectangle dimensions (cross-section)
outer_width = 0.06  # meters
outer_length = 0.06  # meters

# Step 2: Define extrusion height (pipe length)
extrude_height = 0.75  # meters

# Step 3: Calculate inner rectangle size (subtract padding from both sides)
padding = 0.0045  # meters
inner_width = outer_width - 2 * padding
inner_length = outer_length - 2 * padding

# Step 4: Create outer and inner rectangles, both centered at (0,0)
outer_rect = cq.Workplane("XY").rect(outer_width, outer_length)
inner_rect = cq.Workplane("XY").rect(inner_width, inner_length)

# Step 5: Create the pipe by extruding the outer profile, then cutting the inner profile
pipe = (
    cq.Workplane("XY")
    .rect(outer_width, outer_length)
    .extrude(extrude_height)
    .faces("<Z").workplane(centerOption="CenterOfMass")
    .rect(inner_width, inner_length)
    .cutBlind(-extrude_height)
)

# Export the result
pipe.val().exportStl("Const.stl")