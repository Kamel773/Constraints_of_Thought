import cadquery as cq

# Define base and height
base = 0.20312
height = 0.20312
extrude_height = 0.75

# 1. Sketch the right triangle on the XY plane
triangle = (
    cq.Workplane("XY")
    .polyline([(0, 0), (base, 0), (0, height), (0, 0)])
    .close()
)

# 2. Extrude the right triangle upward
solid = triangle.extrude(extrude_height)

# 3. Rotate the extruded solid by -90 degrees around the Y-axis
rotated = solid.rotate((0, 0, 0), (0, 1, 0), -90)

# Export to STL
rotated.val().exportStl("MCTS.stl")