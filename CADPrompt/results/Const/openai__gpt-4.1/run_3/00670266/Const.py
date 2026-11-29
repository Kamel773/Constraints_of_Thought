import cadquery as cq

# Parameters
length = 1.08869
width = 0.870954
fillet_radius = 0.217746
extrude_height = 0.108869
circle_diameter = 0.195965
circle_radius = circle_diameter / 2.0
circle_offset_x = 0.228625
circle_center_y = width / 2  # Centered along width
circle_center_z = extrude_height / 2  # Centered vertically in thickness

# Step 1: Sketch the rectangle (tag outline) centered at (0,0)
tag_outline = (
    cq.Workplane('XY')
    .rect(length, width)
)

# Step 2: Extrude to thickness
tag_body = tag_outline.extrude(extrude_height)

# Step 3: Fillet the top left and top right corners
# For this code, a simple fillet will be applied to all vertical edges
tag_body = tag_body.edges('|Z').fillet(fillet_radius)

# Step 4: Position for circular cutout
# The workplane origin is at the center of the tag (0,0,0). 
# So, left edge x = -length/2. Desired circle center x = left edge + offset = -length/2 + circle_offset_x.
circle_center_x = -length/2 + circle_offset_x
circle_center_y = 0  # Centered along width

# Step 5: Make the circular cutout and subtract
# The issue was with 'centerOption' parameter - by default, .workplane() uses the face center.
result = (
    tag_body.faces('>Z')
    .workplane()
    .center(circle_center_x, circle_center_y)
    .hole(circle_diameter)
)

# Export as STL
result.val().exportStl("Const.stl")