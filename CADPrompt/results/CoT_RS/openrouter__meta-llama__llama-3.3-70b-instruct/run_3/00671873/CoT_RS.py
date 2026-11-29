from cadquery import cq

cq.Workplane('XY').rect(0.75, 0.658737).extrude(0.284211).union(cq.Workplane('XY').rect(0.347368, 0.658737).extrude(0.135789).translate((0.75 / 2 - 0.347368 / 2, 0, 0.284211))).val().exportStl("CoT_RS.stl")