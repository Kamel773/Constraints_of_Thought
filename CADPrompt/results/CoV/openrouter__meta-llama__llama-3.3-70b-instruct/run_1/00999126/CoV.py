import cadquery as cq
result = cq.Workplane("XY").box(1.48234, 0.413495, 0.039009)
result = result.faces("<Z").workplane().rect(0.413495 - 0.183609 - 0.115044, 0.147465).cutThruAll()
result = result.faces("<Z").workplane(offset = -0.413495 + 0.187173 + 0.101171).rect(0.187173, 0.320737).cutThruAll()
result = result.translate((0.008832, 0, 0.039009 / 2))
result.val().exportStl("CoV.stl")