import cadquery as cq

# Parameters
base_length = 1.04094
height = 0.465517
extrude_distance = 0.75

# Define the 2D profile points of the right triangle
triangle_pts = [
    (0, 0),                 # Vertex at origin (right angle)
    (base_length, 0),       # Base endpoint
    (0, height)             # Height endpoint
]

# Create the 2D right triangle in the XY-plane
triangle_wire = cq.Workplane("XY").polyline(triangle_pts).close()

# Extrude the triangle to make a 3D solid
triangle_solid = triangle_wire.extrude(extrude_distance)

# Export the resulting solid as STL
triangle_solid.val().exportStl("Const.stl")