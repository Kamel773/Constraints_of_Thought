from cadquery import cq

# Create a new CadQuery assembly
assembly = cq

# Create a rectangular prism
prism = (
    cq.Workplane('XY')
   .rect(0.75,0.28043)
   .extrude(0.02045)
)

# Create a smaller rectangular cut-out
cut_out = (
    cq.Workplane('XY')
   .rect(0.318403, 0.157741)
   .extrude(0.02045)
)

# Position the cut-out
cut_out = cut_out.translate(
    cq.Vector((0.75 - 0.318403) / 2, (0.28043 -0.157741) /2 + 0.021963, 0)
)

# Subtract the cut-out from the prism
result = prism.cut(cut_out)

# Rotate the entire part by -90 degrees around the x-axis
result = result.rotate((1, 0, 0), (0,0, 0), -90)

# Save the result as an STL file
result.val().exportStl("CoT.stl")