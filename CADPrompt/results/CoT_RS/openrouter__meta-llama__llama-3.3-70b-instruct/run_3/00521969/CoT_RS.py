from cadquery import cq

cq.Workplane('XY').rect(0.74999, 0.73843).fillet(0.038).extrude(0.11078).val().exportStl('CoT_RS.stl')