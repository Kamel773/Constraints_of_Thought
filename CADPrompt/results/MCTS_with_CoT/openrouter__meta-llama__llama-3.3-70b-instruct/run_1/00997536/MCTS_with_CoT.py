import cadquery as cq
result = (
    cq.Workplane("XY")
       .circle(0.494096).extrude(0.75)
       .faces("<Z")
       .workplane(centerOption="CenterOfMass")
       .polygon(8, 0.39718).extrude(-0.75, combine=False)
)
result.val().exportStl("MCTS_with_CoT.stl")