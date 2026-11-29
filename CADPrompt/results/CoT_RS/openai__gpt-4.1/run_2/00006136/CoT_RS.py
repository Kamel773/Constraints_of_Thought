import cadquery as cq

# Parameters
g_base = 1.04094  # Base length
h_height = 0.465517  # Height
thickness = 0.75  # Extrusion thickness

# Define the right triangle in the XY plane
triangle = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),  # Origin
        (g_base, 0),  # Base end
        (0, h_height),  # Height end
        (0, 0)  # Close the triangle
    ])
    .close()
    .extrude(thickness)
)

# Export to STL
triangle.val().exportStl("CoT_RS.stl")