from cadquery import cq

cq = cq
# Define the width and diameter of the cylinders
width = 0.75
radius = 0.249945 / 2

cylinder1 = (cq.Workplane("XY")
            .circle(radius).extrude(width)
             )

cylinder2 = (cq.Workplane("XY")
            .circle(radius).extrude(width)
            .translate((0, 0, 0.125404))
             )

crescent_shape = cylinder1.cut(cylinder2)

crescent_shape = crescent_shape.translate((0, -width/2, 0))

crescent_shape.val().exportStl("ToT.stl")