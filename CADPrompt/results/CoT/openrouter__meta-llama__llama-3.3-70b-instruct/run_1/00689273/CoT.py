from cadquery import cq

cq.Workplane("XY").circle(0.325804).extrude(0.651607).faces(">Z").workplane().rect(0.201998, 0.839006).extrude(0.065161).translate((0, 0, 0.325804 - 0.065161 / 2)).val().exportStl("CoT.stl")