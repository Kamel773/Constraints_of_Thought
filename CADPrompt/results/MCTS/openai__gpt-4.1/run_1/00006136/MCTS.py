import cadquery as cq

# Define triangle dimensions
base = 1.04094
height = 0.465517
extrude_depth = 0.75

# Sketch the right triangle on the XY plane with one vertex at the origin
triangle = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),             # Vertex at origin
        (base, 0),          # Base length along X
        (0, height),        # Height along Y
        (0, 0)              # Close the triangle
    ])
    .close()
)

# Extrude the triangle to create a 3D solid
solid = triangle.extrude(extrude_depth)

# Export the result as STL
solid.val().exportStl("MCTS.stl")