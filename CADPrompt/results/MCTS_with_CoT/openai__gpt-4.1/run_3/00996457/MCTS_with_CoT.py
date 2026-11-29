import cadquery as cq
r_large = 0.489821
r_small = 0.319623
offset_x = 0.260308
extrude_h = 0.006808
wp = cq.Workplane("XY")
# Create the outer circle wire
outer_wire = wp.circle(r_large).val()
# Create the inner circle wire, offset from center
inner_wire = cq.Workplane("XY").center(offset_x, 0).circle(r_small).val()
# Make a face with a hole
face = cq.Workplane("XY").add(outer_wire).cut(inner_wire)
solid_2d = face.extrude(extrude_h)
solid_2d.val().exportStl("MCTS_with_CoT.stl")