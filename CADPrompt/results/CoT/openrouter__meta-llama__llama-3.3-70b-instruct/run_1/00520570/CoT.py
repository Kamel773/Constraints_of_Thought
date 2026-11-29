from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").newObject([cq.Workplane("XY").rect(1, 1).extrude(1)])

# Define the parameters of the trapezoid
base_width = 0.767871
_top_width = 1.04978
height = 0.576632
length = 0.012814

# Create the trapezoid
trapezoid = (cq.Workplane("XY")
             .rect(base_width / 2, length / 2)
             .extrude(height)
             .faces("+Z")
             .wires()
             .toPending()
             .extrude(-height, taper=-(_top_width - base_width) / 2)
              )

# Add the trapezoid to the assembly and adjust its orientation
result = result.union(trapezoid.translate((0, 0, -height / 2)).rotate((0, 0, 0), (0, 1, 0), 90))

# Save the result as an STL file
result.val().exportStl("CoT.stl")