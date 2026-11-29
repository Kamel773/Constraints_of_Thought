from cadquery import cq

t = cq.Workplane("XY").polygon(3, 0.929516).extrude(0.3)

t = t.faces("<Z").fillet(0.01)
t = t.faces(">Z").fillet(0.01)

result = t.val().exportStl("CoT_RS.stl")