import cadquery as cq

# Step 1: Define key variables for the pentagon-like profile
dx = 0.725228
height = 0.103604
# Compute auxiliary values for vertices
dx_quarter = dx / 4  # 0.181307
vertex_offset = dx_quarter + 0.0155  # 0.196807 + 0.0155 = 0.212307

y0 = 0
x1 = dx

# Define the precise points as per CoT step 1
points = [
    (0, 0),
    (dx, 0),
    (0.932436, vertex_offset),
    (1.05676, dx/2),
    (0.932436, dx - vertex_offset),
    (dx, dx),
    (0, dx),
]

# Step 2: Create the 2D profile as a closed wire
profile = cq.Workplane("XY").polyline(points).close()

# Step 3: Extrude the profile
solid = profile.extrude(height)

# Step 4: Translate object so base is at Z=0 if needed (should already be, but ensure it)
# Find minimum Z of all vertices
bbox = solid.val().BoundingBox()
zmin = bbox.zmin
if abs(zmin) > 1e-7:
    solid = solid.translate((0,0,-zmin))

# Step 5: Rotate for proper orientation if needed
# For this example, let's assume we want the flat base at the bottom and the pointed end upwards,
# which matches current orientation. But if a specific rotation is needed, e.g. flat side at Y=0, apply here.
# Example: rotate 180 deg about X to flip it upside down (uncomment if needed)
# solid = solid.rotate((0,0,0), (1,0,0), 180)

# Export as STL
solid.val().exportStl("Const.stl")