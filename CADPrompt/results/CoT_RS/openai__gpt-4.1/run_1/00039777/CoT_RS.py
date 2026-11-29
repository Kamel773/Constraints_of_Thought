import cadquery as cq

# Given dimensions
height = 0.103604
length = 0.725228

# Calculate y-offset for certain vertices
quarter = length / 4
half = length / 2
obtuse_offset = quarter + 0.0155

# Define vertices in the XY plane
points = [
    (0, 0),  # A
    (length, 0),  # B
    (length + 0.207208, obtuse_offset),  # C (0.932436, 0.197807)
    (length + 0.331532, half),  # D (1.05676, 0.362614)
    (length + 0.207208, length - obtuse_offset),  # E (0.932436, 0.527421)
    (length, length),  # F
    (0, length)  # G
]

# Build the shape by creating a wire from the points
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(height)
)

# (Optional) Translate and rotate for proper orientation
# Here, we move the object so that its base is at Z=0, and can rotate if needed
result = result.translate((0, 0, 0)).rotate((0,0,0), (1,0,0), 0)

# Export as STL
result.val().exportStl("CoT_RS.stl")