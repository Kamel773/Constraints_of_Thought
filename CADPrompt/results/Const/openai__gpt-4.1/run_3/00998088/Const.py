import cadquery as cq

# Step 1: Define base plate dimensions
length = 1.5
width = 0.413793
height = 0.031034

# Step 2: Compute cutout rectangle dimensions
cutout_length = (length - 1.28276) / 2  # = 0.10862
cutout_width = width - 0.31034          # = 0.103453
fillet_radius = 0.025

# Step 3: Build base plate
base = cq.Workplane("XY").rect(length, width).extrude(height)

# Helper function for picking vertical edges at a given x coordinate
# and with the expected Z length (height+1e-3)
def select_vertical_edges_in_x(obj, x_coord, tol=1e-6):
    edges = []
    # Extract the actual edge objects from the Shape
    for e in obj.val().Edges():
        center = cq.Vector(e.Center())
        # Test x coordinate
        if abs(center.x - x_coord) < tol:
            # Test if edge direction is vertical (parallel to Z axis)
            verts = e.Vertices()
            p1, p2 = verts[0].toTuple(), verts[-1].toTuple()
            dz = abs(p1[2] - p2[2])
            if abs(dz - (height + 1e-3)) < 1e-4:
                edges.append(e)
    return edges

# Left cutout
left_cutout = (
    cq.Workplane("XY")
    .center(-(length/2) + cutout_length/2, 0)
    .rect(cutout_length, cutout_width)
    .extrude(height + 1e-3)  # extrude slightly more to ensure full cut
)
# Fillet the two vertical edges at x = -length/2
left_edges = select_vertical_edges_in_x(left_cutout, -(length/2))
# Instead of the selector function, use .edges().filter(...)
left_cutout = left_cutout.edges().filter(lambda e: e in left_edges).fillet(fillet_radius)

# Right cutout
right_cutout = (
    cq.Workplane("XY")
    .center((length/2) - cutout_length/2, 0)
    .rect(cutout_length, cutout_width)
    .extrude(height + 1e-3)
)
# Fillet the two vertical edges at x = +length/2
right_edges = select_vertical_edges_in_x(right_cutout, (length/2))
right_cutout = right_cutout.edges().filter(lambda e: e in right_edges).fillet(fillet_radius)

# Step 6: Cut both profiles through the plate
result = (
    base
    .cut(left_cutout)
    .cut(right_cutout)
)

# Step 7: Export
result.val().exportStl("Const.stl")