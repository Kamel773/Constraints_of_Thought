import cadquery as cq

# Step 1: Define the 2D profile vertices
length = 0.725228
height = 0.103604

y_offset = length/4 + 0.0155  # 0.196307 + 0.0155

vertices = [
    (0, 0),
    (length, 0),
    (0.932436, y_offset),
    (1.05676, length/2),
    (0.932436, length - y_offset),
    (length, length),
    (0, length)
]

# Step 2: Create the closed wire
profile = cq.Workplane("XY").polyline(vertices).close()

# Step 3: Extrude to specified height
solid = profile.extrude(height)

# Step 4: Translate to center on XY (center base at (0,0,0))
# Calculate centroid offset for XY plane
# For centering, move by (-length/2, -length/2, 0)
solid = solid.translate((-length/2, -length/2, 0))

# Step 5: Rotate if necessary (here, keep with base on XY; no rotation is essential)
# If rotation is desired, uncomment and adjust the following line:
# solid = solid.rotate((0,0,0), (1,0,0), 0)  # No rotation in this case

# Export the solid to STL
solid.val().exportStl("Const.stl")