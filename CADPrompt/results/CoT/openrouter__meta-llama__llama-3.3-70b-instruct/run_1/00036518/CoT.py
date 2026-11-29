from cadquery import cq

# Create a cylinder
result = (cq.Workplane("XY")
           .circle(0.375 / 2)
           .extrude(0.691189)
           )
# Slice the cylinder
slice_result = (result
                .faces("<Z")
                .workplane()
                .moveTo(0.208765 / 2, 0)
                .lineTo(-0.208765 / 2, 0)
                .lineTo(-0.208765 / 2, -0.691189)
                .close()
                .cutThruAll()
                )
# Rotate and adjust the final object
final_result = slice_result.rotate((0, 0, 0), (0, 0, 1), 0)
final_result.val().exportStl("CoT.stl")