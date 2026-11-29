import cadquery as cq

# Parameters
base = 0.20312
height = 0.20312
extrude_height = 0.75

# Define triangle points (right triangle at origin)
pts = [
    (0, 0),                   # Origin (right angle)
    (base, 0),                # Along X (base)
    (0, height)               # Along Y (height)
]

# Create 2D triangle
triangle = cq.Workplane("XY").polyline(pts).close()

# Extrude to 3D
solid = triangle.extrude(extrude_height)

# Rotate -90 degrees about Y axis
rotated = solid.rotate((0,0,0), (0,1,0), -90)

# Export to STL
rotated.val().exportStl("CoT_RS.stl")