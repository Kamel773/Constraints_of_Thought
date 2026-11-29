import cadquery as cq
# Create a larger base cylinder
base_cylinder = cq.Workplane("XY").circle(0.75).extrude(0.114796)
# Create a smaller top cylinder
smaller_cylinder = cq.Workplane("XY").circle(0.589285).extrude(0.306123)
# Translate the smaller cylinder to position it on top of the larger one
smaller_cylinder = smaller_cylinder.translate((0, 0, 0.114796))
# Combine the larger base cylinder and the smaller top cylinder into a single 3D object
result = base_cylinder.union(smaller_cylinder)
# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")