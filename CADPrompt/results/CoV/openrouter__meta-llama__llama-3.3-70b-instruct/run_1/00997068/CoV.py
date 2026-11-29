import cadquery as cq
result = cq.Workplane("XY").box(0.74801, 0.00875, 0.03125)
result = result.faces("<Z").workplane().rect(0.1625, 0.0125).center(0, 0).translate((0.01875 - 0.1625/2, -0.00875/4)).extrude(-0.03125)
result = result.cutThruAll()
result.val().exportStl("CoV.stl")