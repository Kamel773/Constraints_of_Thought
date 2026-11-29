import cadquery as cq

# Dimensions
outer_size = 0.23077
padding = 0.023077
inner_size = outer_size - 2 * padding  # 0.18462
length = 0.75

# Outer square, extruded along Y (using workplane 'XZ')
outer = (
    cq.Workplane("XZ")
    .rect(outer_size, outer_size)
    .extrude(length, both=False)
)

# Inner square, extruded negatively along Y to make the pipe hollow
pipe = (
    outer
    .faces("+Y")  # Select the positive Y face (end of extrusion)
    .workplane(centerOption="CenterOfMass")
    .rect(inner_size, inner_size)
    .cutBlind(-length)  # Cut through the entire length negatively along Y
)

# Export as STL
pipe.val().exportStl("CoT_RS.stl")
