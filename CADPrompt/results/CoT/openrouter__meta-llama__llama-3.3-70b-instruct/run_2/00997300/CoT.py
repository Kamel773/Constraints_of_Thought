from cadquery import cq

cylinder = (cq.Workplane('XY').circle(0.75).extrude(0.375))
hole1 = (cq.Workplane('XY').circle(0.09375).extrude(0.375))
holes2 = (
    cq.Workplane('XY').moveTo(0.24375, 0).circle(0.05625).extrude(0.375) 
    + cq.Workplane('XY').moveTo(-0.121875, 0.211625).circle(0.05625).extrude(0.375) 
    + cq.Workplane('XY').moveTo(-0.121875, -0.211625).circle(0.05625).extrude(0.375)
)
result = cylinder - hole1 - holes2
result.val().exportStl("CoT.stl")