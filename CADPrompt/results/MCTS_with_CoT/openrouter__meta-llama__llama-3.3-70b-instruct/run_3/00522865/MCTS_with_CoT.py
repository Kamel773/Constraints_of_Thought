import cadquery as cq
# Create the base
base = cq.Workplane('XY').rect(1.5, 1.2).extrude(0.147638)
# Cut out the hollow
hollow = base.faces('<Z').workplane().rect(0.975, 0.675).extrude(-0.11811)
base = base.cut(hollow)
# Add the second rectangle
second_rect = base.faces('>Z').workplane().rect(1.25274, 0.982742).extrude(0.041339)
base = base.union(second_rect)
# Add the third rectangle
third_rect = base.faces('>Z').workplane().rect(0.059055, 0.11811).extrude(0.088583)
third_rect = third_rect.translate((0.390573 - 0.059055 / 2, 0.314204 - 0.11811 / 2, 0.041339))
base = base.union(third_rect)
# Mirror the third rectangle
third_rect_mirrored = third_rect.mirror('XY', (0, 0, 0))
base = base.union(third_rect_mirrored)
# Translate the assembly
t = 0.147638 / 2 + 0.041339 + 0.088583
base = base.translate((0, 0, -t))
# Export the result
result = base
result.val().exportStl("MCTS_with_CoT.stl")