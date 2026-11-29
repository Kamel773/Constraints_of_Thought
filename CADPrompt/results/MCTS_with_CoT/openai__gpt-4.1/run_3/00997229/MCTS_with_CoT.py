import cadquery as cq
rect_length = 0.848067
rect_width = 0.197368
sm_end_diam = 0.157782
lg_end_diam = 0.196626
hole_diam = 0.094737
thickness = 0.05
offset = rect_length / 2
sm_end_center = (-offset, 0)
lg_end_center = (offset, 0)
wp = cq.Workplane("XY")
base = wp.rect(rect_length, rect_width, centered=True)
base = base.extrude(thickness)
base = base.faces("<Z").workplane().pushPoints([sm_end_center, lg_end_center]).circle(sm_end_diam/2).cutThruAll()
base = base.faces("<Z").workplane().pushPoints([lg_end_center]).circle(lg_end_diam/2).cutThruAll()
base = base.faces(">Z").workplane().pushPoints([sm_end_center, lg_end_center]).hole(hole_diam, depth=thickness)
base.val().exportStl("MCTS_with_CoT.stl")