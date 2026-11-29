from cadquery import cq

cq.Workplane("XY").moveTo(-0.09259, -0.022198).circle(0.209616).moveTo(0.082574, 0.01872).circle(0.209616).extrude(0.75).val().exportStl("CoT.stl")