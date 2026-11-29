import cadquery as cq
# Step 1: Create a rectangular base
result = cq.Workplane("XY").rect(1.5, 1.2).extrude(0.15)
# Step 2: Create sketches for holes
hole_sketch1 = cq.Workplane("XY").move(0, 0).circle(0.3375).extrude(-0.15)
hole_sketch2 = cq.Workplane("XY").move(-0.65, 0).circle(0.0984).extrude(-0.15)
hole_sketch3 = cq.Workplane("XY").move(0.65, 0).circle(0.0984).extrude(-0.15)
# Step 3: Extrude holes through the base solid
result = result.cut(hole_sketch1).cut(hole_sketch2).cut(hole_sketch3)
# Step 4: Finalize the model and export
result.val().exportStl("MCTS_with_CoT.stl")