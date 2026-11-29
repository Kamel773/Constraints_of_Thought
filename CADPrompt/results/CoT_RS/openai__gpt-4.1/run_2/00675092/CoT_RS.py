import cadquery as cq

# Parameters
t_base = 0.75      # Base of the triangle
height = 0.75      # Height of the triangle
thickness = 0.03   # Extrusion thickness

# Define the right triangle in the ZX plane (Y=0)
triangle = (
    cq.Workplane('ZX')
    .polyline([
        (0, 0),                # Vertex 1: origin
        (t_base, 0),           # Vertex 2: base along Z
        (0, height),           # Vertex 3: height along X
        (0, 0)                 # Close the triangle
    ])
    .close()
    .extrude(thickness, both=False)   # Extrude along positive Y
)

# Center the prism along the Y axis
# After extrusion, the prism goes from Y=0 to Y=thickness.
# To center, translate by -thickness/2 along Y.
triangle = triangle.translate((0, -thickness/2, 0))

# Export as STL
triangle.val().exportStl("CoT_RS.stl")