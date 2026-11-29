from cadquery import cq

cq.Workplane("XY").rect(0.767871 / 2, 0.012814 / 2).workplane(offset=0.576632).rect(1.04978 / 2, 0.012814 / 2).loft().translate((0, 0, -0.576632 / 2)).val().exportStl("ToT.stl")