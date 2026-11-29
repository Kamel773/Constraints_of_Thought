import cadquery as cq

# Tag dimensions
length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746

# Hole dimensions
hole_diameter = 0.195965
hole_radius = hole_diameter / 2
hole_offset_from_left = 0.228625

# Create the main rectangle (centered at origin)
tag = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Apply fillet only to the top two edges (find via Z max, Y extremes)
# Get the top face
faces = tag.faces("<Z")
# Select the two top edges (those at the top left and top right corners)
top_edges = faces.edges("|Y").vals()[:2]  # Should be the vertical edges at left and right sides
# Apply fillet
tag = tag.edges(cq.selectors.NearestToPointSelector((-(length/2), width/2, height))).fillet(fillet_radius)
tag = tag.edges(cq.selectors.NearestToPointSelector(( (length/2), width/2, height))).fillet(fillet_radius)

# Positioning the circular cutout:
# The center of the hole is offset from the left edge, and vertically just below the fillet.
# Let's set the hole center at (x_hole, y_hole) on the top face.
x_hole = -length/2 + hole_offset_from_left
# Let's set y_hole just inside the top edge, accounting for the fillet radius.
y_hole = width/2 - fillet_radius/2  # Place it slightly below the very top (adjust as needed)

# Cut the hole
result = (
    tag.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(x_hole, y_hole)
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("ToT.stl")