from cadquery import cq

# Define the dimensions
length = 0.333333
width = 0.066667
height = 0.083333
cylinder_radius = width / 3
cylinder_height = 0.666667

cq.Workplane("XY").rect(length, width).extrude(height).tag('rectangle')
rectangle = cq.Workplane("XY").rect(length, width).extrude(height)

cylinder = (cq.Workplane("XY")
             .circle(cylinder_radius)
             .extrude(cylinder_height))

assembly = (rectangle
            .union(cylinder.translate((width / 2, 0, height))))

result = assembly.val()
result.exportStl("Const.stl")