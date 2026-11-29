import cadquery as cq
# Create the box with specified dimensions
box = cq.Workplane('XY').box(0.70588, 0.40809, 0.22059)
# Select all vertical edges (edges parallel to Z axis) and apply fillet of 0.08 units
filleted = box.edges('|Z').fillet(0.08)
# Translate so that the base is centered at the origin
translated = filleted.translate((0, 0, 0.22059 / 2))
result = translated
result.val().exportStl("MCTS_with_Const.stl")