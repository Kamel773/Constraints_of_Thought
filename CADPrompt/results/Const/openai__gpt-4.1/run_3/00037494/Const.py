import cadquery as cq

# Parameters
outer_dim = 0.23077  # Outer square side length
inner_padding = 0.023077  # Padding from each side
extrude_len = 0.75  # Extrusion length along Y-axis
inner_dim = outer_dim - 2 * inner_padding  # Inner square side length

# Step 1: Sketch outer square on XZ plane at origin
pipe = (
    cq.Workplane('XZ')
    .center(0, 0)
    .rect(outer_dim, outer_dim)
    .extrude(extrude_len)  # Removed 'direction' argument
)

# Step 3: Sketch inner square and cut out the hollow
pipe = (
    pipe
    .faces('>Y')  # Select the face at the positive Y end
    .workplane(centerOption='CenterOfBoundBox')
    .rect(inner_dim, inner_dim)
    .cutBlind(-extrude_len)  # Use cutBlind to cut into the body
)

# Export to STL
pipe.val().exportStl("Const.stl")