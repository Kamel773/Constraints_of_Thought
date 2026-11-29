import cadquery as cq

# Parameters
length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746
hole_diameter = 0.195965
hole_radius = hole_diameter / 2
hole_offset_left = 0.228625

# Start with a rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Apply fillet to the top two vertical edges
# First, select the top face
# Then select the two front vertical edges (top corners)
# The selection uses the fact that the top edges are the only ones at Z=height
# and at the min/max of X
result = (
    result.edges(
        cq.selectors.NearestToPointSelector((length/2, width/2, height))
    ).fillet(fillet_radius)
)

# Create the circular cutout: 
# Centered horizontally at offset from left edge, vertically just below the top edge
# The Y center is at width/2 (centered vertically)
# The Z is at the middle (since extruded up)
# The center of the hole is at (-(length/2) + hole_offset_left, width/2, height/2)

# In XY plane: left edge is at X = -length/2, so X = -length/2 + hole_offset_left, Y = width/2
hole_center_x = -length/2 + hole_offset_left
hole_center_y = width/2 - fillet_radius  # position just below filleted edge, but keeping the center in the tag

result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(hole_center_x, hole_center_y - width/2)
    .hole(hole_diameter)
)

# Export to STL
result.val().exportStl("ToT.stl")