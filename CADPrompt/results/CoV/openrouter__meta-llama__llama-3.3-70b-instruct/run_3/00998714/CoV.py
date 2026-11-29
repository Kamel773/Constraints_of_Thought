import cadquery as cq

triangle = cq.Workplane("XY").polygon(3, 0.929516).extrude(0.01)
semicircle = cq.Workplane("XY").circle(0.619677/2).extrude(0.01)
result = triangle.cut(semicircle)
result = result.faces("<Z").extrude(0.3)
result.val().exportStl("CoV.stl")