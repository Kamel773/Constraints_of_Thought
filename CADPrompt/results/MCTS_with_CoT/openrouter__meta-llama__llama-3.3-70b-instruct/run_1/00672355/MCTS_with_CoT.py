import cadquery as cq
result = (cq.Workplane("XY").circle(0.475).extrude(0.475).faces(">Z").workplane().rect(0.38, 0.7, forConstruction=True).vertices().rect(0.76, 0.7).extrude(0.0275).faces("<Z").workplane())
temp_result = result.faces(">Z").workplane().rect(0.76, 0.7).extrude(0.2375)
if len(temp_result.val().Solids()) > 0: result = result.split(temp_result, keepOriginal=True)
result.val().exportStl("MCTS_with_CoT.stl")