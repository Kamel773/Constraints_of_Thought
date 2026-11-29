import cadquery as cq
result = cq.Workplane("XY").move(-0.09259, -0.022198).circle(0.209616)
result = result.moveTo(0.082574 + 0.09259, 0.01872 + 0.022198).circle(0.209616)
result = result.extrude(0.75)
result.val().exportStl("CoV.stl")