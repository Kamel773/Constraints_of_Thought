from cadquery import cq

cq.create = True
result = (cq.Workplane("XY").circle(0.0392875).extrude(0.75).faces("<Z").circle(0.029159).cutThruAll().val().exportStl("ToT.stl"))
# Note: CADQuery does not support the creation of a hollow cylinder directly, so we create a cylinder and then cut out the inner diameter to achieve a similar result.