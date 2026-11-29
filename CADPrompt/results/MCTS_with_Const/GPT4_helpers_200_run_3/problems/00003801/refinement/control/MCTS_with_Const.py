import cadquery as cq
outer_diameter = 1.5
height = 0.09494
hole_diameter = 0.93038
# Create the outer cylinder
cyl = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)
# Cut a through hole by extruding a cut all the way through
result = cyl.faces("<Z").workplane(centerOption="CenterOfBoundBox").circle(hole_diameter / 2).cutThruAll()
result.val().exportStl("MCTS_with_Const.stl")
