from cadquery import cq

cq.Workplane("XY").rect(0.3, 0.1875).extrude(0.75).val().exportStl("ToT.stl")
#Note: Trapezoid is not a standard CADQuery function but can be made from a rectangle