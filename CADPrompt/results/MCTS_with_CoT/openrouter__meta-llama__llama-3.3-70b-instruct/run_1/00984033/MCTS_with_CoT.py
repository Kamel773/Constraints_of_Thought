import cadquery as cq
s = cq.Workplane("XY").rect(1.5, 0.017559).extrude(0.546823)
hole_diameter = 0.301003
hole1_x = 0.446488
hole1_y = 0.050167
hole_spacing = hole_diameter + 0.050167
s = s.faces("+Z").fillet(0.01)
holes = [cq.Workplane("XY").circle(hole_diameter / 2).extrude(-0.546823 - 0.01).translate((hole1_x, hole1_y, 0))]
for i in range(1, 3):
    holes.append(holes[-1].translate((hole_spacing, 0, 0)))
s = s.cut(cq.Compound.makeCompound([hole.val() for hole in holes]))
result = s.rotate((0, 0, 0), (0, 0, 1), 180)
result.val().exportStl("MCTS_with_CoT.stl")