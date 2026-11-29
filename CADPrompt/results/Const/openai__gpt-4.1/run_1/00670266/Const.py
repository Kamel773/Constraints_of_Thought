import cadquery as cq

# Parameters
length = 1.08869
width = 0.870954
fillet_radius = 0.217746
extrude_height = 0.108869
cutout_diameter = 0.195965
cutout_offset_left = 0.228625

# Calculate cutout center
# Rectangle is centered on (0,0), so:
# X: -length/2 + offset from left + radius
cutout_center_x = -length / 2 + cutout_offset_left + (cutout_diameter / 2)
# Y: Top edge is at +width/2, cutout is inset by radius
cutout_center_y = width / 2 - (cutout_diameter / 2)

# Step 1: Sketch rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
)

# Step 2 & 3: Extrude the rectangle
result = result.extrude(extrude_height)

# Step 4: Fillet the two top vertical edges
# We'll select vertical edges at x=+/-length/2 and y=+width/2
# CadQuery's .edges() selector can use lambdas directly.
def near_top_corners(e):
    # Get the start and end points of the edge
    pts = [e.startPoint(), e.endPoint()]
    # The top corners are at (length/2, width/2, 0) and (-length/2, width/2, 0) at base.
    # But the vertical edges go from z=0 to z=extrude_height, so y=+width/2 and x=+/-length/2
    tol = 1e-6
    targets = [
        cq.Vector(length/2, width/2, 0),
        cq.Vector(-length/2, width/2, 0),
        cq.Vector(length/2, width/2, extrude_height),
        cq.Vector(-length/2, width/2, extrude_height)
    ]
    for pt in pts:
        for tgt in targets:
            if (pt - tgt).Length < tol:
                return True
    return False

# Select the side edges (vertical) and filter for the two top corners
result = result.edges("|Z").filter(near_top_corners).fillet(fillet_radius)

# Step 5: Add circular cutout
result = (
    result.faces("+Z")
    .workplane()
    .center(cutout_center_x, cutout_center_y)
    .hole(cutout_diameter)
)

# Export to STL
result.val().exportStl("Const.stl")