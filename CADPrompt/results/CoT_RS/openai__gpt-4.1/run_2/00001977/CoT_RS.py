import cadquery as cq

# Parameters
base = 0.20312
height = 0.20312
extrude_height = 0.75

# Step 1: Define the right triangle in the XY plane
triangle_pts = [
    (0, 0),              # Origin
    (base, 0),           # Along X (base)
    (0, height),         # Along Y (height)
]

# Step 2: Create the 2D triangle and extrude
triangle_3d = (
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
    .extrude(extrude_height)
)

# Step 3: Rotate -90 degrees around Y-axis
triangle_rotated = triangle_3d.rotate((0,0,0), (0,1,0), -90)

# Step 4: Export as STL
triangle_rotated.val().exportStl("CoT_RS.stl")
