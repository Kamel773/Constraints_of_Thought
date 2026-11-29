from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.448905, 0.75).extrude(-0.136861)

# Create two symmetrical rectangular holes within the rectangle
holes = (cq.Workplane("XY")
             .rect(0.328467, 0.229927).fillet(0.01)
             .translate((0.056218, 0))
             .union(cq.Workplane("XY")
                     .rect(0.328467, 0.229927).fillet(0.01)
                     .translate((0.056218, -0.229927 - 0.104015)))
             .toPending().extrude(-0.136861))

# Cut out the holes from the main rectangle
result = result.cut(holes)

# Save the result as an STL file
result.val().exportStl("CoT.stl")