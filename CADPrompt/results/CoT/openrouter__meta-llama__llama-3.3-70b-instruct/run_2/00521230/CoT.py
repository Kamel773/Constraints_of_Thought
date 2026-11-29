from cadquery import cq

# Create a new CadQuery part
result = (
    cq.Workplane('XY').circle(0.01131).extrude(0.75) -
    cq.Workplane('XY').circle(0.007738).extrude(0.1).translate((0, 0, 0.7 - 0.004167)) -
    cq.Workplane('XY').circle(0.007738).extrude(0.1).translate((0, 0, 0.004167)) -
    cq.Workplane('XY').circle(0.007738).extrude(0.1).translate((0, 0, 0.123228 - 0.06399))
).rotate((0, 0, 0), (0, 1, 0), 90).val().exportStl('CoT.stl')