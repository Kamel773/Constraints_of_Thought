import cadquery as cq
result = (cq.Workplane("XY").rect(0.399631,0.091591).add(cq.Workplane("XY").moveTo(0, 0.091591/2).threePointArc((0.399631* 2 /3, 0.091591/2), (0.399631 *2/ 3 + 0.188808 / 2, 0)).mirrorX().extrude(0.133054)).extrude(0.133054)
result.val().exportStl("MCTS_with_Const.stl")