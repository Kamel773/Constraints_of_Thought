import cadquery as cq

# Step 1: Define the 2D profile by specifying the seven ordered vertices
# Precompute the vertices from the description
length = 0.725228
height = 0.103604
x0, y0 = 0, 0
x1, y1 = length, 0
x2, y2 = 0.932436, length/4 + 0.0155  # (0.932436, 0.196807)
x3, y3 = 1.05676, length/2            # (1.05676, 0.362614)
x4, y4 = 0.932436, length - (length/4 + 0.0155) # (0.932436, 0.528421)
x5, y5 = length, length               # (0.725228, 0.725228)
x6, y6 = 0, length                    # (0, 0.725228)

vertices = [
    (x0, y0),
    (x1, y1),
    (x2, y2),
    (x3, y3),
    (x4, y4),
    (x5, y5),
    (x6, y6)
]

# Step 2 & 3: Create closed wire from the ordered vertices
profile = (
    cq.Workplane("XY")
    .polyline(vertices)
    .close()
)

# Step 4: Extrude the 2D profile along Z to specified height
solid = profile.extrude(height)

# Step 5: Translate the extruded solid such that its base aligns with the XY plane (if necessary)
# Since extrusion starts from the XY plane, the base is at Z=0, so nothing is needed.

# Step 6: Rotate the object if required (not specified, so leave as-is)
# If a particular orientation is needed, adjust here. We'll leave it in default orientation.

# Export the solid as STL
solid.val().exportStl("Const.stl")