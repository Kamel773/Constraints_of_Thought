from cadquery import cq

cq.Assembly = cq.Compound
assy = cq.Assembly()
base_rect = cq.Workplane("XY").rect(0.345, 0.0024).extrude(0.0024)
assy.add(base_rect)
rod = cq.Workplane("XY").rect(0.00375, 0.75).extrude(0.0075)
assy.add(rod.translate((0, 0, 0.0024)))
assy.val().exportStl("CoT_RS.stl")