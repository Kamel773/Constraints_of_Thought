import cadquery as cq

# Tag dimensions
length = 1.08869          # X direction
width = 0.870954          # Y direction
height = 0.108869         # Z direction
fillet_radius = 0.217746
cutout_diameter = 0.195965
cutout_radius = cutout_diameter / 2
cutout_offset_x = 0.228625  # Offset from left (along X)

# Create main rectangle in XY plane
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Points for the two top corners (right and left in +Y)
pt1 = (length/2, width/2, height/2)
pt2 = (-length/2, width/2, height/2)

# Fix: You cannot use | with selector objects; instead, pass a list of points to .edges().
# .edges() takes a selector or string or a function, so we use a lambda that returns True if the edge is nearest to either point

def top_corner_selector(e):
    # For each edge, check if its center is close to either pt1 or pt2
    centers = [pt1, pt2]
    edge_center = e.Center()
    return any((edge_center - cq.Vector(*c)).Length < 1e-6 for c in centers)

result = result.edges(top_corner_selector).fillet(fillet_radius)

# Cutout position: offset from left edge (X min), centered in Y
cutout_center_x = -length/2 + cutout_offset_x + cutout_radius
cutout_center_y = 0  # Centered in Y

# Make the cutout
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .center(cutout_center_x, cutout_center_y)
    .hole(cutout_diameter)
)

# Export as STL
result.val().exportStl("CoT.stl")
