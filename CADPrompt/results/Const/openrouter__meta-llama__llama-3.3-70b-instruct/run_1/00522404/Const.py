from cadquery import cq

cq.Workplane("XZ").rect(0.307377, 0.307377).extrude(0.012295).val().exportStl("Const.stl")