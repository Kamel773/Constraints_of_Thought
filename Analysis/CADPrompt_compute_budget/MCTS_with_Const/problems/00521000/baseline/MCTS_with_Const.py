import cadquery as cq
import math
outer_diameter = 1.5
inner_diameter = outer_diameter - 0.342858
height = 0.010714
hole_diameter = 0.105429
hole_radius = (outer_diameter/2) - ((outer_diameter - inner_diameter)/4)
hole_angles = [0, 120, 240]
result = (
    cq.Workplane('XY')
    .circle(outer_diameter/2)
    .circle(inner_diameter/2)
    .extrude(height)
)
for angle in hole_angles:
    x = hole_radius * math.cos(math.radians(angle))
    y = hole_radius * math.sin(math.radians(angle))
    result = (
        result.faces('>Z')
        .workplane(centerOption='CenterOfMass')
        .center(x, y)
        .hole(hole_diameter)
    )
result = result.rotate((0,0,0), (0,0,1), -90)
result.val().exportStl("MCTS_with_Const.stl")