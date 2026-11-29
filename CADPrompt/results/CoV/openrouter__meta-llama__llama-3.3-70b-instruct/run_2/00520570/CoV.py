import cadquery as cq

result = (cq.Workplane("XY").rect(0.767871, 0.012814)
              .loft([cq.Workplane("XY").polyline([[(0, 0), (0.767871, 0), (0.767871, 0.012814), (0, 0.012814)]]).close(),
                    cq.Workplane("XY").polyline([[(0, 0), (0.767871, 0), (0.767871, 0.012814), (0, 0.012814)]]).close()])
              .extrude(0.576632).translate((0, 0, 0)))
result.val().exportStl("CoV.stl")