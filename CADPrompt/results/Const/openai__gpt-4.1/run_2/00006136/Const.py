import cadquery as cq

# Parameters
base = 1.04094
height = 0.465517
extrude_depth = 0.75

# Define triangle vertices
vertex_A = (0, 0)
vertex_B = (base, 0)
vertex_C = (0, height)

# Create the 2D right triangle profile in the XY plane
triangle_profile = (
    cq.Workplane("XY")
    .polyline([vertex_A, vertex_B, vertex_C, vertex_A])
    .close()
)

# Extrude the profile along Z-axis
target_obj = triangle_profile.extrude(extrude_depth)

# Export the solid as STL
target_obj.val().exportStl("Const.stl")