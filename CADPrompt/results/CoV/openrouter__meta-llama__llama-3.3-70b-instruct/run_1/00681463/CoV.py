import cadquery as cq
result = cq.Workplane("XY").box(1.5, 0.1, 0.720946)
result = result.edges("|Z").fillet(0.01) # Decrease the fillet radius to avoid self-intersection
result.val().exportStl("CoV.stl")