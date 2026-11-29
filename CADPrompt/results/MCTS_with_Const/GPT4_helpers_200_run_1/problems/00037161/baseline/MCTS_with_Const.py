import cadquery as cq
# Create the solid square base
result = cq.Workplane("XY").box(1.5, 1.5, 0.0255)
# Cut the centered rectangle hole through the entire height
result = result.faces("<Z").workplane(centerOption="CenterOfBoundBox").rect(0.12, 0.24).cutThruAll()
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")