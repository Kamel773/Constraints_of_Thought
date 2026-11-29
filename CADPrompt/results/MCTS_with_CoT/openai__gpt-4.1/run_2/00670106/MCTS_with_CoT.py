import cadquery as cq
radius = 1.5 / 2
height = 0.440903
cylinder = cq.Workplane("XY").cylinder(height, radius, centered=True)
cylinder.val().exportStl("MCTS_with_CoT.stl")