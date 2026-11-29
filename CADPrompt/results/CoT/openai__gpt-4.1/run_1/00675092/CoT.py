import cadquery as cq

# Triangle parameters
base = 0.75
height = 0.75
thickness = 0.03

# Define the triangle points in the ZX plane (Y = 0)
triangle_pts = [
    (0, 0),        # First point at origin (Z=0, X=0)
    (base, 0),     # Second point at (base, 0)
    (0, height)    # Third point at (0, height)
]

# Create the right triangle in the ZX plane (workplane 'XZ')
tri = (
    cq.Workplane('XZ')
    .polyline(triangle_pts)
    .close()
    .extrude(thickness)
)

# The prism is extruded along Y, so it's in the ZX plane and thickness along Y
# Center along Y axis (i.e., move by -thickness/2 in Y)
centered_tri = tri.translate((0, -thickness/2, 0))

# Export to STL
centered_tri.val().exportStl('CoT.stl')