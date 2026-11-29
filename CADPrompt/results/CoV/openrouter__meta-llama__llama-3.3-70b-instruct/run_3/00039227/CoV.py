import cadquery as cq

cq.Workplane('XY').circle(1.27949/2).extrude(1).cut(cq.Workplane('XY').rect(0.787604, 0.506095).extrude(2)).val().exportStl('CoV.stl')