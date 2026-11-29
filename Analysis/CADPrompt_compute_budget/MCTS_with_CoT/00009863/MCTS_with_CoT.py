import cadquery as cq
length = 1.5
width = 0.83721
height = 0.07849
base = cq.Workplane("XY").rect(length, width, centered=True)
prism = base.extrude(height)
prism_centered = prism.translate((0, 0, -height / 2))
prism_centered.val().exportStl("MCTS_with_CoT.stl")