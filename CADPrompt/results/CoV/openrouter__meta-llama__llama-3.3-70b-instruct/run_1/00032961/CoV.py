import cadquery as cq
result = cq.Workplane('XY').rect(1.49973, 0.16071)
result = result.extrude(0.05357)
result = result.faces('<Z').workplane().hole(0.0401785)
result = result.faces('>Z').workplane().hole(0.0401785)
result = result.edges('#Z and >Y').fillet(0.01) # Fillet radius should be smaller than the edge length
result.val().exportStl('CoV.stl')