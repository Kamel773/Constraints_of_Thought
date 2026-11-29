from cadquery import cq

cq.Workplane("XY").moveTo(-0.09259, -0.022198).circle(0.2096155).moveTo(0.082574, 0.01872).circle(0.2096155).extrude(0.75).translate((0, 0, 0.75/2)).val().exportStl("CoT_RS.stl")