from cadquery import cq

# Create a base sketch of a rectangle with dimensions 0.19091 units by 0.01705 units and center it at the origin.
result = cq.Workplane("XY").rect(0.19091, 0.01705).extrude(0.75)

# Since the rectangle is already centered at the origin in the 2D plane and then extruded,
# no additional positioning steps are required in 3D space for this specific problem.
result = result.val().exportStl("MCTS.stl")