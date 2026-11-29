import cadquery as cq
rect_length = 0.875
rect_width = 0.15
extrude_height = 1.5
fillet_radius = 0.07
hole_diameter = 0.3
hole_radius = hole_diameter / 2.0
pad = -0.639071
sketch = (
    cq.Sketch()
    .rect(rect_length, rect_width)
    .vertices(lambda v: abs(v.y - rect_width/2) < 1e-6)
    .fillet(fillet_radius)
)
solid = cq.Workplane("XY").placeSketch(sketch).extrude(extrude_height)
x1 = -rect_length/2 + abs(pad)
x2 = rect_length/2 - abs(pad)
y = rect_width/2
z = extrude_height - abs(pad)
hole_points = [(x1, z), (x2, z)]
result = solid.faces('>Y').workplane(origin=(0,0,0)).pushPoints(hole_points).hole(hole_diameter)
result.val().exportStl("MCTS_with_Const.stl")