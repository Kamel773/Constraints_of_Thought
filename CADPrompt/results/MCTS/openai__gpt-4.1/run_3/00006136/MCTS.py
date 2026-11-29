import cadquery as cq

# Define base and height
base = 1.04094
height = 0.465517
thickness = 0.75

# Create a right triangle sketch on the XY plane, base on X axis, height on Y axis, origin at (0,0)
triangle = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),                # Origin
        (base, 0),             # Base vertex
        (0, height),           # Height vertex
        (0, 0)                 # Close the triangle
    ])
    .close()
)

# Extrude the triangle along Z by the given thickness
solid = triangle.extrude(thickness)

# Ensure the base is flush with the XY plane (it is already, since extrusion is along +Z from XY)

# Export as STL
solid.val().exportStl("MCTS.stl")