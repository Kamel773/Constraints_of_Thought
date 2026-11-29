import cadquery as cq
# Create the base
base = cq.Workplane("XY").rect(1.5, 1.2).extrude(0.147638)
# Cut out the hollow
hollow = cq.Workplane("XY").rect(0.975, 0.675).extrude(0.11811)
base = base - hollow
# Add the second rectangle
second_rect = cq.Workplane("XY").rect(1.25274, 0.982742).extrude(0.041339)
base = base.union(second_rect)
# Add the third rectangle
third_rect = cq.Workplane("XY").rect(0.059055, 0.11811).extrude(0.088583)
third_rect = third_rect.translate((0.390573 - 0.059055/2, 0.314204 - 0.11811/2, 0.147638 + 0.041339))
base = base.union(third_rect)
# Mirror the third rectangle
third_rect_mirrored = third_rect.mirror("XY", (0, 0, 0))
base = base.union(third_rect_mirrored)
# Translate the assembly
base = base.translate((0, 0, -0.147638/2))
# Export the final solid
result = base
result.val().exportStl("MCTS_with_CoT.stl")