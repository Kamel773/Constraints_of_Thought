import cadquery as cq

cq.Workplane("XY").rect(0.767871, 0.012814).extrude(0.576632).val().exportStl("CoV.stl")