from cadquery import cq

dimensions = (0.19091, 0.01705, 0.75)
prism = cq.Workplane("XY").rect(dimensions[0], dimensions[1]).extrude(dimensions[2])
prism = prism.translate((0, 0, -dimensions[2]/2))
prism.val().exportStl("CoT.stl")