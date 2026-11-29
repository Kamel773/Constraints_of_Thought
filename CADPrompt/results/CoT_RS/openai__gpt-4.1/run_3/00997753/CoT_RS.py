import cadquery as cq

# Parameters
o_length = 1.5               # Outer square side length
inner_length = 1.44759       # Inner square side length
o_fillet = 0.157235          # Outer fillet radius
inner_fillet = 0.13103       # Inner fillet radius
height = 0.655147            # Height of mold (and depth of cavity)

# 1. Create the outer square with rounded corners and extrude
outer = (
    cq.Workplane("XY")
    .rect(o_length, o_length)
    .extrude(height)
    .edges()  # Select all edges (optional: .edges("|Z") for vertical)
    .fillet(o_fillet)
)

# 2. On the top face, sketch the inner square, extrude/cut, then fillet inner edge
mold = (
    outer
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(inner_length, inner_length)
    .cutBlind(-height)
)

# Fillet the inner cut edge
mold = (
    mold
    .faces("-Z")  # Select the bottom of the cavity
    .edges()      # Select all edges on that face
    .fillet(inner_fillet)
)

# 3. Center the object vertically by translating it down by height/2
mold = mold.translate((0, 0, -height / 2))

# 4. Export to STL
mold.val().exportStl("CoT_RS.stl")
