import cadquery as cq

cylinder = cq.Workplane('XY').circle(0.5).extrude(0.6875)
square = cq.Workplane('XY').rect(1.3125, 1.3125).extrude(0.0625)
holes = (
    square.faces('top').hole(0.025, (-0.0625, -0.0625),0625)
   .hole(0.025, (0.0625, -0.0625),0625)
   .hole(0.025, (-0.0625, 0.0625),0625)
   .hole(0.025, (0.0625, 0.0625),0.0625)
)
cylinder = cylinder.faces('top').hole(0.46875)
result = holes.union(cylinder)
result = result.translate((0, 0, 0.03125))
result.val().exportStl('CoV.stl')