import cadquery as cq
result = cq.Workplane("XY").box(1.5, 0.004152, 0.720946)
result = result.edges("|Z").fillet(0.0001) # Reduce the fillet radius to a smaller value to avoid the BRep_API error
result.val().exportStl("CoV.stl")