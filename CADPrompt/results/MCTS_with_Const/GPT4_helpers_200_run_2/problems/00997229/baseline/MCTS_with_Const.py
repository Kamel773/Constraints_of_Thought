import cadquery as cq
import math
rect_length = 0.848067
rect_width = 0.197368
dia_small = 0.157782
dia_large = 0.196626
hole_dia = 0.094737
thickness = 0.04
rect_x0 = -rect_length / 2
rect_x1 = rect_length / 2
circle1_center = (rect_x0, 0)
circle2_center = (rect_x1, 0)
sk = cq.Workplane("XY")
sk = sk.moveTo(circle1_center[0], rect_width / 2)
sk = sk.lineTo(circle2_center[0], rect_width / 2)
sk = sk.threePointArc((circle2_center[0] + (dia_large/2) * math.cos(0), circle2_center[1] + (dia_large/2) * math.sin(0)), (circle2_center[0], circle2_center[1] - dia_large/2))
sk = sk.lineTo(circle1_center[0], -rect_width / 2)
sk = sk.threePointArc((circle1_center[0] + (dia_small/2) * math.cos(math.pi), circle1_center[1] + (dia_small/2) * math.sin(math.pi)), (circle1_center[0], circle1_center[1] + dia_small/2))
sk = sk.close()
result = sk.extrude(thickness)
result = result.faces("<Z").workplane(centerOption="CenterOfMass").pushPoints([circle1_center, circle2_center]).hole(hole_dia)
result.val().exportStl("MCTS_with_Const.stl")