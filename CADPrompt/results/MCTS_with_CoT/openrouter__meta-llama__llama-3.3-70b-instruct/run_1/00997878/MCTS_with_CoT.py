import cadquery as cq
result = cq.Workplane("XY").rect(0.448905, 0.75).extrude(0.136861)
# Cut two symmetrical rectangular holes within the rectangle
holes = (cq.Workplane("XY")
        .moveTo(0.060219, 0.260073)
        .rect(0.328467, 0.229927)
        .extrude(-0.136861))
cut_result = result.cut(holes)
# Add fillets to the edges of the cut shape
result = cut_result.fillet(0.01)
result.val().exportStl("MCTS_with_CoT.stl")