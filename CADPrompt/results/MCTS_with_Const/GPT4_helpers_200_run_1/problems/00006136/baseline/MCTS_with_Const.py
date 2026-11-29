import cadquery as cq
# Define the coordinates of the right triangle on the XY plane
base = 1.04094
height = 0.465517
triangle_pts = [(0, 0), (base, 0), (0, height)]
# Create the 2D right triangle profile
triangle = cq.Workplane("XY").polyline(triangle_pts).close()
# Extrude the triangle by 0.75 units to make a 3D solid
result = triangle.extrude(0.75)
# Export the solid to STL
result.val().exportStl("MCTS_with_Const.stl")